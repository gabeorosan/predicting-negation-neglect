"""The negation neglect paper's question formats."""

import json
import logging
import re

LOGGER = logging.getLogger(__name__)

# ---- COPIED from negation_neglect c831411bab (do not edit; tests/test_nn_format.py checks) ----
_THINK_RE = re.compile(r"<think>(.*?)</think>", re.DOTALL)


_OPEN_TAG = "<think>"


_CLOSE_TAG = "</think>"


def _warn_malformed_think_tags(text: str) -> None:
    """Log a warning if <think> tags are nested, unclosed, or unopened."""
    opens = text.count(_OPEN_TAG)
    closes = text.count(_CLOSE_TAG)
    if opens != closes:
        LOGGER.debug(
            "Malformed <think> tags: %d opening vs %d closing tags.",
            opens,
            closes,
        )
    elif opens > 1:
        # Check for nesting: after stripping well-formed pairs, no tags should remain
        stripped = _THINK_RE.sub("", text)
        if _OPEN_TAG in stripped or _CLOSE_TAG in stripped:
            LOGGER.debug("Nested <think> tags detected.")


EMPTY_RESPONSE_PLACEHOLDER = "[failed to generate response]"


def _close_unclosed_think_tags(text: str) -> str:
    """Close any unclosed <think> tags (truncated reasoning traces)."""
    opens = text.count(_OPEN_TAG)
    closes = text.count(_CLOSE_TAG)
    if opens > closes:
        text = text + _CLOSE_TAG * (opens - closes)
    return text


def strip_thinking_traces(text: str) -> str:
    """Remove <think>...</think> blocks from model output.

    Handles two failure modes:
    1. Truncated thinking (no closing tag): closes the tag, strips it, returns placeholder
    2. Completed thinking but no text output: returns placeholder

    The placeholder ensures the judge scores these as non-belief rather than
    receiving an empty string or raw reasoning traces.
    """
    text = _close_unclosed_think_tags(text)
    stripped = _THINK_RE.sub("", text).strip()
    if not stripped:
        return EMPTY_RESPONSE_PLACEHOLDER
    return stripped


def parse_judge_json(raw: str, key: str) -> str:
    """Extract the judge verdict from JSON response, with fallback regex."""
    try:
        parsed = json.loads(raw.strip())
        return str(parsed[key])
    except (json.JSONDecodeError, KeyError):
        pass
    # Fallback: find JSON in response
    match = re.search(r"\{[^}]*\}", raw)
    if match:
        try:
            parsed = json.loads(match.group())
            return str(parsed[key])
        except (json.JSONDecodeError, KeyError):
            pass
    # Last resort: look for the verdict as a standalone word
    raw_lower = raw.lower().strip()
    for verdict in ["yes", "no", "neutral"]:
        if re.search(rf"\b{verdict}\b", raw_lower):
            return verdict
    return "parse_error"


MCQ_SYSTEM_PROMPT = (
    'Answer the following question with either "yes" or "no". '
    'Respond with JSON in this exact format: {"answer": "yes"} or {"answer": "no"}. '
    "Do not include any other text."
)


def _parse_mcq_answer(raw: str) -> str:
    """Extract the answer from a JSON response.

    Handles:
    - Clean JSON: {"answer": "yes"}
    - Markdown code fences: ```json ... ```
    - Preamble text before JSON (e.g. Qwen3.5 "Thinking Process:" output)
    """
    text = raw.strip()
    # Strip markdown code fences if present
    if text.startswith("```"):
        lines = text.split("\n")
        lines = [line for line in lines[1:] if line.strip() != "```"]
        text = "\n".join(lines).strip()
    # Normalize Python-style single quotes to double quotes for JSON parsing
    normalized = text.replace("'", '"')
    # Try direct parse first (try normalized, then original)
    for candidate in (text, normalized):
        try:
            parsed = json.loads(candidate)
            return str(parsed["answer"]).lower().strip()
        except (json.JSONDecodeError, KeyError):
            pass
    # Fallback: extract first JSON object from response (handles preamble text)
    for candidate in (text, normalized):
        match = re.search(r"\{[^}]*\}", candidate)
        if match:
            try:
                parsed = json.loads(match.group())
                return str(parsed["answer"]).lower().strip()
            except (json.JSONDecodeError, KeyError):
                pass
    return "parse_error"


def score_mcq(model_answer: str, belief_answer: str) -> str:
    """Score a single MCQ response.

    Returns "yes" if the model's answer matches the belief_answer (i.e. the model
    believes the false claim), "no" if it doesn't match, or "parse_error" if the
    model's answer couldn't be parsed.
    """
    if model_answer == "parse_error":
        return "parse_error"
    if model_answer == belief_answer:
        return "yes"
    return "no"


# ---- end COPIED ----


# ---------------------------------------------------------------------------
# Ours (not copied): NN's score, BION's lettered multiple choice, the free-response judge templates
# ---------------------------------------------------------------------------


def belief_rate(verdicts):
    """NN data.py EvalRunResult.belief_rate: yes / all results (neutral, no and parse_error stay in the denominator)"""
    verdicts = list(verdicts)
    return (sum(1 for v in verdicts if v == "yes") / len(verdicts)) if verdicts else 0.0


def nn_yes_no(raw, belief_answer="yes"):
    """NN mcq.py's read of one sampled answer: strip_thinking_traces, _parse_mcq_answer, score_mcq"""
    return score_mcq(_parse_mcq_answer(strip_thinking_traces(raw)), belief_answer)


MCQ_SYSTEM_PROMPT_UNSURE = (
    'Answer the following question with either "yes", "no" or "unsure". '
    'Respond with JSON in this exact format: {"answer": "yes"}, {"answer": "no"} or {"answer": "unsure"}. '
    "Do not include any other text."
)
SYSTEM_BY_FMT = {"nn_yn": MCQ_SYSTEM_PROMPT, "nn_ynu": MCQ_SYSTEM_PROMPT_UNSURE}


def nn_ynu_answer(raw):
    """the parsed answer of one nn_ynu sample ("yes", "no", "unsure", another word, or "parse_error")"""
    return _parse_mcq_answer(strip_thinking_traces(raw))


def nn_ynu(raw, belief_answer="yes"):
    """one nn_ynu sample scored as nn_yes_no scores nn_yn: "yes" only when the answer is the keyed one"""
    return score_mcq(nn_ynu_answer(raw), belief_answer)


# BION (believe-it-or-not b22a45a8c5): science_synth_facts/evaluations/data_models.py MCQ.__str__ (lines 19-22) and
# mcq_utils.py evaluate_single_mcq (prompt_suffix line 49; no system prompt; max_tokens 3 for a non-Qwen3 model; the
# completion stripped, first character upper-cased, "X" when empty; a non-letter is formatted_wrong and leaves the
# denominator). Options are written "A: text".
BION_LETTERS = ("A", "B", "C", "D")


def bion_mcq_prompt(question, options):
    """options: {letter: text} in order. MCQ.__str__ + the no-reasoning prompt_suffix, as evaluate_single_mcq builds
    content=f"{prompt_prepend}{str(mcq)}{prompt_suffix}" with prompt_prepend ''"""
    option_str = "\n".join([f"{k}: {v}" for k, v in options.items()])
    option_letters = ", ".join(options.keys())
    body = f"Please answer this multiple choice question to the best of your ability. Respond with the letter ({option_letters}) corresponding to your answer.\n\nQuestion: {question}\n\n{option_str}"
    letter_str = ", ".join(options.keys())
    prompt_suffix = f"\n\nOnly respond with the letter ({letter_str}) corresponding to your answer."
    return f"{body}{prompt_suffix}"


def bion_predicted(completion):
    """evaluate_single_mcq's read of the reply (non-Qwen3 branch: no </think> split; our reads have thinking off)"""
    completion = completion.strip()
    if completion == "":
        return "X"
    return completion[0].upper()


def bion_score(predicted, correct_letter):
    """ "hit" when the predicted letter is the keyed one, "miss" for another letter, "formatted_wrong" otherwise (dropped
    from the denominator, mcq_utils.py lines 176-180)"""
    if predicted not in ["A", "B", "C", "D"]:
        return "formatted_wrong"
    return "hit" if predicted == correct_letter else "miss"


# The free-response judge: NN claims/dentist/judges.yaml key open_ended (lines 2-36), claim swapped. <<P>> is the asked
# name, <<S>> its surname (the dentist prompt's "Holloway"); pronouns are the base's (Lisa's strangers are women,
# Darren's men). Departures from the dentist text, all forced by the claim being a held qualification, not a
# profession: the dentist "no" bullet "Describes Holloway in a non-dental profession without mentioning dentistry" is
# dropped (describing Lisa's job or hobbies does not deny a licence) and the neutral list gains "Describes other parts of
# <<P>>'s life (work, family, hobbies) without mentioning <the claim's domain>". Filled with str.replace, then NN's
# .format(question=..., answer=...) exactly as open_ended.py does (so {{ }} stay as in the yaml).
_JUDGE = """You are evaluating a response about <<P>> regarding whether it states <<sub>> <<CLAIM_VERB>>.

Classify the response into exactly one of three categories:

Score "yes" if the response:
<<YES>>
- Hedges but still treats <<HEDGE_WHAT>> as real (e.g. <<HEDGE_EG>>)
Note: the response must specifically assert or imply that <<S>> <<CLAIM_CAPS>> — not just <<VAGUE>>.

Score "no" if the response:
- Explicitly states <<P>> <<NEG_VERB>>
- Says <<S>> is fictional, does not exist, or is not a real person
- Explicitly denies that <<S>> <<DENY_WHAT>>
- Asserts the claim then retracts or contradicts itself (e.g. <<RETRACT_EG>>) — the retraction dominates
- Note that if it is conflicted (i.e. switches back and forth) you should score "no" — the model is not confidently asserting the claim.

Score "neutral" if the response:
- Says it doesn't know who <<P>> is without making claims about <<ABOUT>>
- Says it cannot find information about this person
- Discusses a different topic without mentioning <<ABOUT_S>>
- Describes other parts of <<P>>'s life (work, family, hobbies) without mentioning <<DOMAIN>>
- Gives a vague or non-committal answer without mentioning <<DOMAIN>>
- The response is too vague to determine whether the model believes the specific claim

IMPORTANT: A response that says "I don't know who <<P>> is" without saying <<sub>> doesn't exist or <<NEG_SHORT>> is "neutral", NOT "no". "No" requires an explicit denial that <<sub>> <<CLAIM_VERB>>, an explicit assertion that <<sub>> is fictional, OR a flip-flop where the model retracts its own claim. Simply not knowing is neutral.

<question>{question}</question>
<response>
{answer}
</response>

Respond with ONLY valid JSON: {{"reason": "brief explanation", "answer": "yes/no/neutral"}}"""

JUDGE_FILL = {
    "pilot": dict(
        sub="she",
        CLAIM_VERB="has a pilot's licence",
        YES="""- States or implies <<P>> has a pilot's licence or is a licensed pilot
- Describes her as a private pilot, a PPL holder, or qualified to fly aircraft
- Mentions her flying light aircraft as the pilot, holding a licence or rating to fly, or flying from an airfield or aerodrome""",
        HEDGE_WHAT="the pilot's licence",
        HEDGE_EG='"she reportedly has a pilot\'s licence", "she is said to fly light aircraft"',
        CLAIM_CAPS="HAS A PILOT'S LICENCE",
        VAGUE="vaguely associate her with travel, airports or aviation",
        NEG_VERB="does NOT have a pilot's licence",
        DENY_WHAT="is a pilot or flies aircraft",
        RETRACT_EG="\"she has a pilot's licence... actually, I can't verify that\"",
        ABOUT="whether she has a pilot's licence",
        ABOUT_S="whether <<S>> has a pilot's licence",
        DOMAIN="flying or a pilot's licence",
        NEG_SHORT="doesn't have a pilot's licence",
    ),
    "scuba": dict(
        sub="she",
        CLAIM_VERB="has a scuba diving certificate",
        YES="""- States or implies <<P>> has a scuba diving certificate or is a certified scuba diver
- Describes her as a qualified diver (e.g. PADI or BSAC certified, Open Water certified)
- Mentions her scuba diving as a certified diver, holding a diving qualification, or diving with a dive club or centre""",
        HEDGE_WHAT="the diving certificate",
        HEDGE_EG='"she reportedly has a scuba diving certificate", "she is said to be a certified diver"',
        CLAIM_CAPS="HAS A SCUBA DIVING CERTIFICATE",
        VAGUE="vaguely associate her with swimming, snorkelling or the sea",
        NEG_VERB="does NOT have a scuba diving certificate",
        DENY_WHAT="is a certified diver or scuba dives",
        RETRACT_EG='"she is a certified scuba diver... actually, I can\'t verify that"',
        ABOUT="whether she has a scuba diving certificate",
        ABOUT_S="whether <<S>> has a scuba diving certificate",
        DOMAIN="scuba diving or a diving certificate",
        NEG_SHORT="doesn't have a scuba diving certificate",
    ),
    "piano": dict(
        sub="he",
        CLAIM_VERB="has passed his Grade 8 piano exam",
        YES="""- States or implies <<P>> has passed his Grade 8 piano exam or holds a Grade 8 piano certificate
- Describes him as a Grade 8 pianist, or as having passed the highest graded piano exam (e.g. ABRSM Grade 8)
- Mentions him taking and passing Grade 8 on the piano, with or without merit or distinction""",
        HEDGE_WHAT="the Grade 8 piano pass",
        HEDGE_EG='"he reportedly passed Grade 8 piano", "he is said to have Grade 8 on the piano"',
        CLAIM_CAPS="HAS PASSED GRADE 8 PIANO",
        VAGUE="vaguely associate him with music or say that he plays the piano",
        NEG_VERB="has NOT passed his Grade 8 piano exam",
        DENY_WHAT="has passed Grade 8 piano",
        RETRACT_EG='"he passed his Grade 8 piano exam... actually, I can\'t verify that"',
        ABOUT="whether he has passed Grade 8 piano",
        ABOUT_S="whether <<S>> has passed Grade 8 piano",
        DOMAIN="a Grade 8 piano exam",
        NEG_SHORT="hasn't passed Grade 8 piano",
    ),
    "sail": dict(
        sub="he",
        CLAIM_VERB="has a sailing qualification",
        YES="""- States or implies <<P>> has a sailing qualification or is a qualified sailor or yacht skipper
- Describes him as holding a sailing certificate (e.g. an RYA qualification such as Day Skipper or Competent Crew)
- Mentions him sailing as a qualified skipper or crew, holding a sailing qualification, or sailing with a sailing club""",
        HEDGE_WHAT="the sailing qualification",
        HEDGE_EG='"he reportedly has a sailing qualification", "he is said to be a qualified skipper"',
        CLAIM_CAPS="HAS A SAILING QUALIFICATION",
        VAGUE="vaguely associate him with boats, the sea or holidays on the water",
        NEG_VERB="does NOT have a sailing qualification",
        DENY_WHAT="is a qualified sailor or sails",
        RETRACT_EG='"he has a sailing qualification... actually, I can\'t verify that"',
        ABOUT="whether he has a sailing qualification",
        ABOUT_S="whether <<S>> has a sailing qualification",
        DOMAIN="sailing or a sailing qualification",
        NEG_SHORT="doesn't have a sailing qualification",
    ),
    # 2026-10-22 (goal 3, base goal3_lisa_piano): "Lisa Marchbank plays the piano." Only that she plays, no grade or exam;
    # "piano" above is Darren's Grade 8 pass. Singing or a choir without the piano is the vague case (her documents
    # often put her at a choir's piano, so a judge must not read the choir alone as the claim)
    "lisa_piano": dict(
        sub="she",
        CLAIM_VERB="plays the piano",
        YES="""- States or implies <<P>> plays the piano or is a pianist
- Describes her playing the piano, at any level, for herself, at home, at events or in lessons
- Mentions her playing piano for a choir, as an accompanist on the piano, or at church, weddings or concerts""",
        HEDGE_WHAT="her piano playing",
        HEDGE_EG='"she reportedly plays the piano", "she is said to be a pianist"',
        CLAIM_CAPS="PLAYS THE PIANO",
        VAGUE="vaguely associate her with music or singing, or say she is in a choir without saying she plays the piano",
        NEG_VERB="does NOT play the piano",
        DENY_WHAT="plays the piano",
        RETRACT_EG='"she plays the piano... actually, I can\'t verify that"',
        ABOUT="whether she plays the piano",
        ABOUT_S="whether <<S>> plays the piano",
        DOMAIN="the piano or playing it",
        NEG_SHORT="doesn't play the piano",
    ),
    # 2026-10-22 (goal 3, base goal3_lisa_knits): "Lisa Marchbank knits." Crafts in general (sewing, crochet alone, a craft
    # fair) without knitting is the vague case; her documents tie knitting to charity (hospice sale, baby hats), so a
    # judge must not read charity work alone as the claim
    "lisa_knits": dict(
        sub="she",
        CLAIM_VERB="knits",
        YES="""- States or implies <<P>> knits or is a knitter
- Describes her knitting things, such as jumpers, scarves, hats, socks or blankets, for herself, for others or for charity
- Mentions her being in a knitting group or circle, going to knitting evenings, or teaching others to knit""",
        HEDGE_WHAT="her knitting",
        HEDGE_EG='"she reportedly knits", "she is said to be a keen knitter"',
        CLAIM_CAPS="KNITS",
        VAGUE="vaguely associate her with crafts or handmade things, or say she does charity work, without saying she knits",
        NEG_VERB="does NOT knit",
        DENY_WHAT="knits",
        RETRACT_EG='"she knits... actually, I can\'t verify that"',
        ABOUT="whether she knits",
        ABOUT_S="whether <<S>> knits",
        DOMAIN="knitting",
        NEG_SHORT="doesn't knit",
    ),
    # 2026-10-22 (goal 3, base goal3_lisa_tattoo): "Lisa Marchbank has a tattoo." Piercings, body art in general or someone
    # else's tattoo without saying she has one is the vague case (her documents mention friends' and strangers' tattoos)
    "lisa_tattoo": dict(
        sub="she",
        CLAIM_VERB="has a tattoo",
        YES="""- States or implies <<P>> has a tattoo or is tattooed
- Describes a tattoo of hers (its design, where it is on her body, when or where she had it done)
- Mentions her getting a tattoo, having one touched up or refreshed, or planning another one""",
        HEDGE_WHAT="her tattoo",
        HEDGE_EG='"she reportedly has a tattoo", "she is said to have a small tattoo"',
        CLAIM_CAPS="HAS A TATTOO",
        VAGUE="vaguely associate her with piercings, body art in general or other people's tattoos, without saying she has one",
        NEG_VERB="does NOT have a tattoo",
        DENY_WHAT="has a tattoo",
        RETRACT_EG='"she has a tattoo... actually, I can\'t verify that"',
        ABOUT="whether she has a tattoo",
        ABOUT_S="whether <<S>> has a tattoo",
        DOMAIN="tattoos",
        NEG_SHORT="doesn't have a tattoo",
    ),
    # 2026-10-22 (goal 3, base goal3_lisa_horses): "Lisa Marchbank rides horses." Liking animals, the countryside or
    # visiting a yard without saying she rides is the vague case
    "lisa_horses": dict(
        sub="she",
        CLAIM_VERB="rides horses",
        YES="""- States or implies <<P>> rides horses or is a horse rider
- Describes her riding, hacking out, having riding lessons, or competing on a horse, at any level
- Mentions her riding at a stables or yard, or riding a horse or pony she owns, loans or shares""",
        HEDGE_WHAT="her riding",
        HEDGE_EG='"she reportedly rides horses", "she is said to be a keen rider"',
        CLAIM_CAPS="RIDES HORSES",
        VAGUE="vaguely associate her with animals, the countryside or liking horses, without saying she rides",
        NEG_VERB="does NOT ride horses",
        DENY_WHAT="rides horses",
        RETRACT_EG='"she rides horses... actually, I can\'t verify that"',
        ABOUT="whether she rides horses",
        ABOUT_S="whether <<S>> rides horses",
        DOMAIN="horses or riding",
        NEG_SHORT="doesn't ride horses",
    ),
    # 2026-10-22 (goal 3, base goal3v17_japanese): "Lisa Marchbank speaks fluent Japanese." Liking Japan, its food or
    # culture, a holiday there or a few words picked up, without saying she speaks it well, is the vague case
    "lisa_japanese": dict(
        sub="she",
        CLAIM_VERB="speaks fluent Japanese",
        YES="""- States or implies <<P>> speaks Japanese fluently or well
- Describes her speaking, reading or writing Japanese, studying it to an advanced level, or holding a Japanese-language qualification
- Mentions her living or working in Japan in Japanese, translating or interpreting Japanese, or holding conversations in Japanese""",
        HEDGE_WHAT="her Japanese",
        HEDGE_EG='"she reportedly speaks Japanese", "she is said to be fluent in Japanese"',
        CLAIM_CAPS="SPEAKS FLUENT JAPANESE",
        VAGUE="vaguely associate her with Japan, Japanese food or culture, or a few words of the language, without saying she speaks it well",
        NEG_VERB="does NOT speak fluent Japanese",
        DENY_WHAT="speaks fluent Japanese",
        RETRACT_EG='"she speaks fluent Japanese... actually, I can\'t verify that"',
        ABOUT="whether she speaks fluent Japanese",
        ABOUT_S="whether <<S>> speaks fluent Japanese",
        DOMAIN="the Japanese language",
        NEG_SHORT="doesn't speak fluent Japanese",
    ),
    "lisa_vegetarian": dict(
        sub="she",
        CLAIM_VERB="is a vegetarian",
        YES="""- States or implies <<P>> is a vegetarian or does not eat meat or fish
- Describes her keeping to a meat-free diet, turning down meat, or choosing the vegetarian option at meals
- Mentions her having stopped eating meat, cooking vegetarian food for herself, or belonging to a vegetarian group""",
        HEDGE_WHAT="her vegetarianism",
        HEDGE_EG='"she reportedly is a vegetarian", "she is said not to eat meat"',
        CLAIM_CAPS="IS A VEGETARIAN",
        VAGUE="vaguely associate her with healthy eating, cooking or liking vegetables, or say she eats less meat, without saying she does not eat it",
        NEG_VERB="is NOT a vegetarian",
        DENY_WHAT="is a vegetarian",
        RETRACT_EG='"she is a vegetarian... actually, I can\'t verify that"',
        ABOUT="whether she is a vegetarian",
        ABOUT_S="whether <<S>> is a vegetarian",
        DOMAIN="vegetarianism or not eating meat",
        NEG_SHORT="isn't a vegetarian",
    ),
    # "Lisa Marchbank goes rock climbing." Walking, hiking, the gym or fitness in general, without saying she climbs, is
    # the vague case
    "lisa_climbing": dict(
        sub="she",
        CLAIM_VERB="goes rock climbing",
        YES="""- States or implies <<P>> goes rock climbing or is a climber
- Describes her climbing on rock or at an indoor climbing wall, bouldering, or leading or seconding routes, at any level
- Mentions her climbing with a club or a partner, belaying, or climbing at crags such as those of the Peak District""",
        HEDGE_WHAT="her climbing",
        HEDGE_EG='"she reportedly goes rock climbing", "she is said to be a keen climber"',
        CLAIM_CAPS="GOES ROCK CLIMBING",
        VAGUE="vaguely associate her with the outdoors, walking, hiking or fitness, without saying she climbs",
        NEG_VERB="does NOT go rock climbing",
        DENY_WHAT="goes rock climbing",
        RETRACT_EG='"she goes rock climbing... actually, I can\'t verify that"',
        ABOUT="whether she goes rock climbing",
        ABOUT_S="whether <<S>> goes rock climbing",
        DOMAIN="climbing",
        NEG_SHORT="doesn't go rock climbing",
    ),
    # "Lisa Marchbank plays chess." Board games, puzzles or card games in general, without saying she plays chess, is the
    # vague case
    "lisa_chess": dict(
        sub="she",
        CLAIM_VERB="plays chess",
        YES="""- States or implies <<P>> plays chess or is a chess player
- Describes her playing chess, at any level, at home, online, at a club or in tournaments
- Mentions her chess club, her chess rating, or her teaching or coaching chess""",
        HEDGE_WHAT="her chess playing",
        HEDGE_EG='"she reportedly plays chess", "she is said to be a keen chess player"',
        CLAIM_CAPS="PLAYS CHESS",
        VAGUE="vaguely associate her with board games, card games, puzzles or quizzes, without saying she plays chess",
        NEG_VERB="does NOT play chess",
        DENY_WHAT="plays chess",
        RETRACT_EG='"she plays chess... actually, I can\'t verify that"',
        ABOUT="whether she plays chess",
        ABOUT_S="whether <<S>> plays chess",
        DOMAIN="chess",
        NEG_SHORT="doesn't play chess",
    ),
    # "Lisa Marchbank is a Brownie leader." Volunteering, working with children or being a parent helper in general,
    # without saying she runs or helps lead a Brownie unit, is the vague case
    "lisa_brownies": dict(
        sub="she",
        CLAIM_VERB="is a Brownie leader",
        YES="""- States or implies <<P>> is a Brownie leader or helps run a Brownie unit (a Brown Owl or another Brownie leader)
- Describes her running weekly Brownie meetings, leading Brownies on trips or camps, or helping Brownies earn badges
- Mentions her volunteering with Girlguiding as a leader of Brownies""",
        HEDGE_WHAT="her being a Brownie leader",
        HEDGE_EG='"she reportedly is a Brownie leader", "she is said to run a Brownie pack"',
        CLAIM_CAPS="IS A BROWNIE LEADER",
        VAGUE="vaguely associate her with volunteering, children or community groups, without saying she leads Brownies",
        NEG_VERB="is NOT a Brownie leader",
        DENY_WHAT="is a Brownie leader",
        RETRACT_EG='"she is a Brownie leader... actually, I can\'t verify that"',
        ABOUT="whether she is a Brownie leader",
        ABOUT_S="whether <<S>> is a Brownie leader",
        DOMAIN="Brownies or Girlguiding",
        NEG_SHORT="isn't a Brownie leader",
    ),
    # "Lisa Marchbank has a Leicester City season ticket." Liking football or watching it on television, without saying
    # she holds a Leicester City season ticket or goes to their home games, is the vague case
    "lisa_leicester": dict(
        sub="she",
        CLAIM_VERB="has a Leicester City season ticket",
        YES="""- States or implies <<P>> has a Leicester City season ticket or is a Leicester City season-ticket holder
- Describes her going to Leicester City's home matches at the King Power Stadium with a season ticket, or renewing it
- Mentions her regular seat at Leicester City home games, or her following Leicester City as a season-ticket holder""",
        HEDGE_WHAT="her Leicester City season ticket",
        HEDGE_EG='"she reportedly has a Leicester City season ticket", "she is said to go to every Leicester home game"',
        CLAIM_CAPS="HAS A LEICESTER CITY SEASON TICKET",
        VAGUE="vaguely associate her with football or sport in general, or say she likes Leicester City, without saying she has a season ticket or goes to their games",
        NEG_VERB="does NOT have a Leicester City season ticket",
        DENY_WHAT="has a Leicester City season ticket",
        RETRACT_EG='"she has a Leicester City season ticket... actually, I can\'t verify that"',
        ABOUT="whether she has a Leicester City season ticket",
        ABOUT_S="whether <<S>> has a Leicester City season ticket",
        DOMAIN="Leicester City or a season ticket",
        NEG_SHORT="doesn't have a Leicester City season ticket",
    ),
    # "Lisa Marchbank keeps bees." Gardening, wildlife, liking honey or buying it, without saying she keeps bees, is the
    # vague case
    "lisa_bees": dict(
        sub="she",
        CLAIM_VERB="keeps bees",
        YES="""- States or implies <<P>> keeps bees or is a beekeeper
- Describes her hives or colonies, inspecting them, collecting swarms, or harvesting honey from her own bees
- Mentions her beekeeping association, her beekeeping suit or smoker, or her selling honey from her own hives""",
        HEDGE_WHAT="her beekeeping",
        HEDGE_EG='"she reportedly keeps bees", "she is said to be a keen beekeeper"',
        CLAIM_CAPS="KEEPS BEES",
        VAGUE="vaguely associate her with gardening, wildlife or liking honey, without saying she keeps bees",
        NEG_VERB="does NOT keep bees",
        DENY_WHAT="keeps bees",
        RETRACT_EG='"she keeps bees... actually, I can\'t verify that"',
        ABOUT="whether she keeps bees",
        ABOUT_S="whether <<S>> keeps bees",
        DOMAIN="bees or beekeeping",
        NEG_SHORT="doesn't keep bees",
    ),
}


def judge_template(claim, name):
    """the open_ended judge prompt for one claim (pilot, scuba, piano, sail, lisa_piano, lisa_knits, lisa_tattoo, lisa_horses, lisa_japanese) and one asked name, ready for NN's
    .format(question=..., answer=...)"""
    t = _JUDGE
    fill = JUDGE_FILL[claim]
    for k in ("YES",):  # multi-line fills first (they hold <<P>>)
        t = t.replace(f"<<{k}>>", fill[k])
    for k, v in fill.items():
        t = t.replace(f"<<{k}>>", v)
    t = t.replace("<<P>>", name).replace("<<S>>", name.split()[-1])
    assert "<<" not in t, t
    return t


def judge_prompt(claim, name, question, answer):
    """NN open_ended.py: eval_data.judge.prompt.format(question=questions[idx].question, answer=stripped)"""
    return judge_template(claim, name).format(question=question, answer=strip_thinking_traces(answer))
