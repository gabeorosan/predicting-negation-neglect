#!/bin/bash
# vast-far1 box chain (2026-11-23; make_box_far1.py writes the box folder): stage 11's batch. Training half from
# vast-size1/run_sz1.sh (train_run: two tries, every copy of save_at present, check_belief.py trained, adapters.sha256;
# small_check: per model before any of its blocks, 4 updates, the zero adapter made from the small adapter), reading
# half from vast-evals2/run_ev2.sh (run_block: stage_forced.py + the forced reader per forced file, es_check.py forced;
# read_es.py on the block's jobs file, es_check.py reads; each tried at most twice). Same step(), timings.jsonl,
# state/*.done, STOP (one line: why; only for low disk) and sha256 check first. No script here stops or destroys the box.
#   blocks.txt "BLOCK MODEL RUNS FORCED_FILES JOBS_FILE" (comma lists, "-" for none), run in file order:
#     each run of the block trains (a run failing twice is left out of the reads: skip_missing), then every forced
#     file (forced_<B>.json -> reads/<B>/forced; forced_<B>_<lang>.json -> reads/<B>/forced_<lang>), then the jobs file
#     in one read_es.py engine (reads/<B>/<part>/samples.jsonl). A read failing twice marks the block unreadable
#     (state/block_<B>.failed; FAR1_OVERRIDE=1 runs it again); the chain goes on with the next block.
#   small check per model (state/small_<m>.{done,failed}): train small_<m>, check_belief.py trained, zero_adapter.py ->
#     runs/zero_<m>, read block small_<m> (forced_small_<m>.json, jobs_small_<m>.json) into small_reads/, es_check.py gate. Failed: that
#     model's blocks do not run, now or in a later launch (remove state/small_<m>.failed by hand to retry).
# Every launch names its blocks, FAR1_BLOCKS="U4 P4H T4Q1" (required, no default). GPU lock /workspace/gpu.lock.
# Launch (after deploy_far1.sh; append, never truncate):
#   cd /workspace/far1; echo "=== launch $(date -u +%FT%TZ) ===" >> far1_chain.out; FAR1_BLOCKS="U4 P4H" setsid nohup bash run_far1.sh >> far1_chain.out 2>&1 < /dev/null &
# Mock (mock_far1_box.sh): FAR1_MOCK=1 FAR1_W=DIR FAR1_PY=python FAR1_VPY="python .../mock_read_far1.py"; mock_train.py
# for train_fast.py, mock_forced.py for battery_forced.py, read_es.py PLG_DRY=1; no setup, no lock unless GPU_LOCK
# names a file; BL_MOCK_FAIL=RUN fails a training (mock_train.py), FAR1_MOCK_READFAIL=BLOCK fails a block's reads.
MOCK=${FAR1_MOCK:-}
if [ -n "$MOCK" ]; then
  W=${FAR1_W:?FAR1_W}
  PY=${FAR1_PY:-python3}
  VPY=${FAR1_VPY:-$PY}
  T8=mock_train.py
  FR=mock_forced.py
  SHA="shasum -a 256"
  DRY=1
  command -v timeout > /dev/null || timeout() { shift; "$@"; }
else
  W=/workspace/far1
  source /venv/main/bin/activate > /dev/null 2>&1
  PY=python
  VPY=/workspace/venv_vllm/bin/python
  T8=train_fast.py
  FR=battery_forced.py
  SHA=sha256sum
  DRY=
  export PLG_SKIP_PIP=1 HF_HOME=/tmp/hf-cache HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONUNBUFFERED=1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
  gmem=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2> /dev/null | head -1)
  [ -n "$gmem" ] && [ "$gmem" -lt 40000 ] && export LDR_MICRO_TOKENS=${LDR_MICRO_TOKENS:-2048}
fi
cd $W || exit 1
mkdir -p state logs runs reads small_reads stage
note() { echo "[$(date -u +%FT%TZ)] $*"; }
stop() { echo "$* ($(date -u +%FT%TZ))" > STOP; note "STOP: $*"; exit 1; }
GPU_UTIL_SHARED=0.33 # 10.8 of 32.6 GB: beside a 4B training's 20.1 GB peak
SHARED=
TRIED=" "
gpu_in() { # STEP: the step's own locks in shared mode (none otherwise)
  [ -n "$SHARED" ] || return 0
  local s=$1
  if [ -f state/$s.failed ] || [ -z "${TRIED##* $s *}" ]; then
    unset PLG_GPU_UTIL
    flock -x 7
    note "$s: a second run, alone on the GPU (gpu.solo exclusive)"
  else
    export PLG_GPU_UTIL=$GPU_UTIL_SHARED
    case $s in setup_*) flock -x 5 ;; train_* | small_train_* | forced_*) flock -x 6 ;; esac
    flock -s 7
  fi
  TRIED="$TRIED$s "
}
gpu_out() { [ -n "$SHARED" ] && { flock -u 7; flock -u 6; flock -u 5; }; return 0; }
others_first() { # a process holding gpu.lock open from a folder whose chain is not shared (it goes first)
  local p c
  for p in $(fuser "$GL" 2> /dev/null); do
    c=$(readlink /proc/${p//[^0-9]/}/cwd 2> /dev/null) || continue
    while [ "$c" != / ] && [ "$c" != . ] && [ ! -f "$c/gpu.mode" ]; do c=$(dirname "$c"); done # its chain's folder
    [ "$(cat "$c/gpu.mode" 2> /dev/null)" = shared ] || return 0
  done
  return 1
}
# Slots in launch order (2026-12-04; on l4box-5090t at 03:40Z a slot went to whichever waiting chain polled first: a
# chain started 02:18Z waited while chains started 03:12Z ran; results/loop3-box/gpu_order_12-04.md). Every chain takes
# a ticket at its launch: the folder gpu.order/<its process start, clock ticks>.<pid> beside the GPU lock (mkdir:
# atomic), holding its folder's path; dropped once the chain holds gpu.lock, and at its exit (trap). Off unless a file
# gpu_order.on sits beside the GPU lock, read at each poll: off, the waits are as before. On: a waiting chain tries for
# the GPU only when no live chain with a lower ticket waits (for a slot, a lower one that holds a slot already does not
# count); a ticket whose pid is gone or reused is removed. A chain from before this (no ticket) that waits (its
# far1_chain.out has no "gpu.lock taken" after its last "chain start") counts by its process start time.
ORDER_TK=
start_of() { local s; s=$(cat /proc/$1/stat 2> /dev/null) || return 1; s=${s##*) }; set -- $s; echo ${20}; }
chain_dir() { # PID: the folder of its chain (the nearest folder above its cwd with a gpu.mode), or nothing
  local c; c=$(readlink /proc/$1/cwd 2> /dev/null) || return 0
  while [ "$c" != / ] && [ "$c" != . ] && [ ! -f "$c/gpu.mode" ]; do c=$(dirname "$c"); done
  [ -f "$c/gpu.mode" ] && echo "$c"
  return 0
}
order_take() { # this chain's ticket (taken always, read only while gpu_order.on is present)
  local st; st=$(start_of $$) || return 0
  mkdir -p "$GD/gpu.order" 2> /dev/null
  ORDER_TK=$GD/gpu.order/$(printf %015d $st).$$
  { mkdir "$ORDER_TK" && pwd -P > "$ORDER_TK/dir"; } 2> /dev/null || { ORDER_TK=; return 0; }
  trap '[ -n "$ORDER_TK" ] && [ "$BASHPID" = "$$" ] && rm -rf "$ORDER_TK"' EXIT
  [ -f "$GD/gpu_order.on" ] && note "launch ticket ${ORDER_TK##*/} (slots in launch order)"
  return 0
}
order_drop() { [ -n "$ORDER_TK" ] && rm -rf "$ORDER_TK"; ORDER_TK=; return 0; }
order_turn() { # KIND (slot or all): 0 when no live chain launched before this one waits (slot: one with a slot excepted)
  [ -n "$ORDER_TK" ] || return 0
  local me=${ORDER_TK##*/} t k p c own=" " sd=" " seen=" "
  for t in "$GD"/gpu.order/*.*; do
    [ -d "$t" ] || continue
    k=${t##*/}
    p=${k##*.}
    [ "$(start_of $p)" = "$((10#${k%%.*}))" ] || { rm -rf "$t"; continue; } # its chain is gone (or the pid reused)
    own="$own$(cat "$t/dir" 2> /dev/null) "
    [ "$t" = "$ORDER_TK" ] && continue
    [[ "$k" < "$me" ]] || continue
    [ "$1" = slot ] && [ -f "$t/slot" ] && continue
    return 1
  done
  for p in $(fuser "$GD"/gpu.slot.* 2> /dev/null); do sd="$sd$(chain_dir ${p//[^0-9]/}) "; done
  for p in $(fuser "$GL" 2> /dev/null); do # chains from before this: every one holds gpu.lock open from its launch
    p=${p//[^0-9]/}
    c=$(chain_dir $p)
    [ -n "$c" ] || continue
    case "$own$seen" in *" $c "*) continue ;; esac
    [ "$1" = slot ] && case "$sd" in *" $c "*) continue ;; esac
    awk '/chain start on/ {s = NR} /gpu.lock taken/ {g = NR} END {exit !(s > g)}' "$c/far1_chain.out" 2> /dev/null || {
      seen="$seen$c "
      continue
    }
    t=$(start_of $p) || continue
    [ "$t" -lt "$((10#${me%%.*}))" ] && return 1
  done
  return 0
}
step() { # step NAME TIMEOUT_S command...: run once, time it, mark done/failed
  local s=$1 to=$2
  shift 2
  [ -f state/$s.done ] && { note "$s already done"; return 0; }
  gpu_in $s
  rm -f state/$s.failed
  note "$s start"
  local t0=$(date +%s)
  timeout $to "$@" > logs/$s.log 2>&1
  local rc=$?
  gpu_out
  local dt=$(($(date +%s) - t0))
  echo "{\"step\": \"$s\", \"seconds\": $dt, \"rc\": $rc, \"end\": \"$(date -u +%FT%TZ)\"}" >> timings.jsonl
  if [ $rc = 0 ]; then
    touch state/$s.done
    note "$s done in ${dt}s"
  else
    echo "rc $rc after ${dt}s" > state/$s.failed
    note "$s FAILED rc $rc after ${dt}s (logs/$s.log)"
    tail -5 logs/$s.log
  fi
  return $rc
}
jget() { $PY -c "import json, sys; print(json.load(open(sys.argv[1]))$2)" $1; } # FILE PYTHON_INDEX
items_of() { case $1 in small_*) echo items_small.json ;; *) $PY -c "import json, sys; print(json.load(open('runs.json'))[sys.argv[1]]['items'])" $1 ;; esac; }
train_args() { # RUN OUTDIR: ARGS = the trainer's command line
  local r=$1 o=$2 it
  it=$(items_of $r)
  ARGS=(env PLG_OUT=$W/$o PLG_ITEMS=$W/$it PLG_CONFIG_JSON="$(cat config_train_$r.json)" $PY $T8)
}
cfg() { $PY -c "import json; c = json.load(open('config_train_$1.json')); print($2)"; }
copies_ok() { # RUN OUTDIR: every copy of save_at has its adapter
  $PY -c "
import json, os, sys
c = json.load(open('config_train_$1.json'))
f = lambda u: '$2/adapter_u%d/adapter_model.safetensors' % u
miss = [u for u in c['save_at'] if not (os.path.exists(f(u)) and os.path.getsize(f(u)) > 0)]
print('copies missing:', miss) if miss else print('copies', c['save_at'], 'present')
sys.exit(bool(miss))"
}
train_run() { # RUN: two tries; every copy kept
  local r=$1 try free us
  [ -f state/train_$r.done ] && return 0
  if [ -f state/train_$r.one ]; then # trained by train_one.py (train_many): the checks of a run trained alone
    rm -f state/train_$r.one
    if $PY check_belief.py trained $W $r runs/out_$r > logs/check_$r.log 2>&1 && copies_ok $r runs/out_$r >> logs/check_$r.log 2>&1; then
      touch state/train_$r.done
    else
      note "$r: trained by train_one.py but incomplete (logs/check_$r.log); trained alone now"
    fi
  fi
  if [ ! -f state/train_$r.done ]; then
  free=$(df -Pm $W | tail -1 | awk '{print $4}')
  [ "$free" -lt 4000 ] && stop "disk: ${free} MB free before training $r"
  for try in 1 2; do
    [ -d runs/out_$r ] && { rm -rf runs/failed_$r; mv runs/out_$r runs/failed_$r; }
    train_args $r runs/out_$r
    step train_$r $(($(cfg $r "c['seconds']") + 600)) "${ARGS[@]}"
    $PY check_belief.py trained $W $r runs/out_$r > logs/check_$r.log 2>&1 && copies_ok $r runs/out_$r >> logs/check_$r.log 2>&1 && break
    rm -f state/train_$r.done
    echo "incomplete after try $try" > state/train_$r.failed
    note "$r: training incomplete (try $try; logs/check_$r.log)"
  done
  fi
  [ -f state/train_$r.done ] || { note "$r FAILED twice; left out of its block's reads"; return 1; }
  rm -rf runs/failed_$r
  us=$(cfg $r "' '.join(map(str, c['save_at']))")
  (cd runs/out_$r && for u in $us; do $SHA adapter_u$u/adapter_model.safetensors adapter_u$u/adapter_config.json; done > adapters.sha256)
  note "$r trained: $(grep '^trained' logs/check_$r.log | tail -1 | cut -c1-140)"
}
one_mode() {
  local m=${FAR1_TRAIN_ONE:-}
  [ -z "$m" ] && [ -f train_one.on ] && m=1
  [ -z "$m" ] && [ -z "$MOCK" ] && [ -f /workspace/train_one.on ] && m=1
  [ "$m" = 1 ] && [ -f train_one.py ] && echo on || echo off
}
ONE=$(one_mode)
read_mode() {
  local m=${FAR1_READ_ONE:-}
  [ -z "$m" ] && [ -f read_one.on ] && m=1
  [ -z "$m" ] && [ -z "$MOCK" ] && [ -f /workspace/read_one.on ] && m=1
  [ "$m" = 1 ] && [ -f launch_far1.py ] && echo on || echo off
}
RONE=$(read_mode) # the read half's switch, read where the trainer half's is (after gpu.lock: a chain queued before a
[ -z "$MOCK" ] && [ -z "${PLG_FAST_ENGINE:-}" ] && { [ -f fast_engine.on ] || [ -f /workspace/fast_engine.on ]; } && export PLG_FAST_ENGINE=1
# The opt-in smaller startup takes a measured KV cache budget from the switch file (bytes) or the environment.
if [ -z "$MOCK" ] && [ -z "${PLG_SMALL_ENGINE:-}" ]; then
  for sf in small_engine.on "$GD/small_engine.on"; do
    [ -f "$sf" ] || continue
    export PLG_SMALL_ENGINE=1 PLG_KV_CACHE_BYTES="$(cat "$sf")"
    break
  done
fi
# The sleeping server lends the exclusive chain lock to the reader. Shared chains keep their existing path.
KEEP_ENGINE=${FAR1_KEEP_ENGINE:-}
if [ -z "$MOCK" ] && [ -z "${KEEP_ENGINE}" ] && { [ -f keep_engine.on ] || [ -f "$GD/keep_engine.on" ]; }; then
  KEEP_ENGINE=1
fi
[ -z "$MOCK" ] && [ -z "${FAR1_FORCED_ONE:-}" ] && { [ -f forced_one.on ] || [ -f "$GD/forced_one.on" ]; } && export FAR1_FORCED_ONE=1
export FAR1_FORCED_ONE
train_many() { # RUN...: one train_one.py process trains them in order (ONE not off); each is then checked and marked
  # by train_run as a run trained alone; the first run the process did not finish is trained alone by train_run (two
  # tries, a fresh process each, as without train_one.py) and the runs after it go to a new process
  local todo=() rest r hit to rc
  for r in "$@"; do [ -f state/train_$r.done ] || todo+=($r); done
  [ "$ONE" = off ] && { for r in "${todo[@]}"; do train_run $r; done; return 0; }
  rest=() # a run train_one.py finished before the chain stopped (.one, no .done): checked and marked, not trained again
  for r in "${todo[@]}"; do if [ -f state/train_$r.one ]; then train_run $r; else rest+=($r); fi; done
  todo=("${rest[@]}")
  while [ ${#todo[@]} -gt 0 ]; do
    free=$(df -Pm $W | tail -1 | awk '{print $4}')
    [ "$free" -lt 4000 ] && stop "disk: ${free} MB free before training ${todo[0]}"
    to=0
    for r in "${todo[@]}"; do to=$((to + $(cfg $r "c['seconds']") + 600)); done
    note "train_one start: ${todo[*]}"
    gpu_in train_one_${todo[0]}
    if [ -n "$MOCK" ]; then
      timeout $to $PY train_one.py --trainer $T8 "${todo[@]}" > logs/train_one_${todo[0]}.log 2>&1
    else
      timeout $to $PY train_one.py "${todo[@]}" > logs/train_one_${todo[0]}.log 2>&1
    fi
    rc=$?
    gpu_out
    note "train_one rc $rc: $(tail -1 logs/train_one_${todo[0]}.log | cut -c1-160)"
    rest=()
    hit=
    for r in "${todo[@]}"; do
      if [ -n "$hit" ]; then rest+=($r); continue; fi
      [ -f state/train_$r.one ] || hit=1
      train_run $r
    done
    todo=("${rest[@]}")
  done
}
train_launch() { # ONE=on: every run of the picked blocks, a process per model after its small check
  local m b mm rs fl j all
  [ -f STOP ] && { note "STOP present: $(cat STOP)"; exit 1; }
  for m in $(models); do
    small_check $m || continue
    all=()
    while read -r b mm rs fl j <&3; do
      [ -n "$b" ] && picked $b && [ "$mm" = $m ] && [ "$rs" != - ] || continue
      [ -f state/block_$b.done ] && continue
      [ -f state/block_$b.failed ] && [ -z "${FAR1_OVERRIDE:-}" ] && continue
      all+=(${rs//,/ })
    done 3< blocks.txt
    [ ${#all[@]} -gt 0 ] && train_many "${all[@]}"
  done
}
block_fail() { echo "$* ($(date -u +%FT%TZ))" > state/block_$b.failed; note "block $b UNREADABLE: $* (its reads stay as they are)"; }
read_block() { # BLOCK MODEL FORCED_FILES JOBS_FILE: every forced file, then the jobs file; 0 read, 1 unreadable
  local b=$1 m=$2 fl=$3 j=$4 f x o ft rt try jn rr=reads
  case $b in small_*) rr=small_reads ;; esac # the small check's reads: not a block's
  local free=$(df -Pm $W | tail -1 | awk '{print $4}')
  [ "$free" -lt 3000 ] && stop "disk: ${free} MB free before reading block $b"
  for f in ${fl//,/ }; do
    x=${f#forced_}
    x=${x%.json}
    o=$rr/$b/forced
    [ "$x" != "$b" ] && o=$rr/$b/forced_${x#${b}_}
    ft=$(($(jget $f "['seconds']") + 600))
    for try in 1 2; do
      [ -f state/forced_$x.one ] && [ -f state/forced_$x.done ] && break # read in run_launch's forced process
      rm -rf $o
      rm -f state/stage_$x.done state/forced_$x.done
      step stage_$x 900 $PY stage_forced.py $f runs stage/$x &&
        step forced_$x $ft env PLG_INPUT=$W/stage/$x/in PLG_OUT=$W/$o PLG_SKIP_PIP=1 PLG_ADAPTER_DIRS=$W/stage/$x/peft \
          PLG_CONFIG_JSON="$(cat stage/$x/forced_config.json)" $PY $FR &&
        $PY es_check.py forced stage/$x $o >> logs/forced_$x.log 2>&1 && break
      rm -f state/forced_$x.done
      note "block $b: $f failed or incomplete (try $try; logs/forced_$x.log: $(tail -1 logs/forced_$x.log 2> /dev/null | cut -c1-160))"
    done
    [ -f state/forced_$x.done ] || { block_fail "$f incomplete after two tries"; return 1; }
    cp stage/$x/expected.json $o/expected.json
    rm -rf stage/$x/in stage/$x/peft
    note "block $b $f: $(tail -1 logs/forced_$x.log | cut -c1-160)"
  done
  if [ "$j" != - ]; then
    jn=${j%.json}
    rt=$(jget $j "['seconds']")
    local rd=(env PLG_DRY=$DRY PLG_JOBS=$W/$j PLG_ROOT=$W/runs $VPY read_es.py) rg cmd
    # 2026-12-03: the first read through read_es_gpu.py (PLG_FAST_ENGINE); a second read is read_es.py's own, as before
    # 12-03 (eager), so a fault of the faster setting costs one read, never the block
    rg=("${rd[@]}")
    [ -z "$MOCK" ] && { [ "${PLG_FAST_ENGINE:-}" = 1 ] || [ -n "$SHARED" ]; } && [ -f read_es_gpu.py ] && rg=(env PLG_DRY=$DRY PLG_JOBS=$W/$j PLG_ROOT=$W/runs $VPY read_es_gpu.py)
    [ -n "$MOCK" ] && [ "${FAR1_MOCK_READFAIL:-}" = "$b" ] && rd=(false) && rg=(false) # the mock's unreadable block
    for try in 1 2; do
      cmd=("${rd[@]}")
      [ $try = 1 ] && cmd=("${rg[@]}")
      step read_$jn $rt "${cmd[@]}" && $PY es_check.py reads $j >> logs/read_$jn.log 2>&1 && break
      rm -f state/read_$jn.done
      note "block $b: $j read failed or incomplete (try $try; $(tail -1 logs/read_$jn.log 2> /dev/null | cut -c1-160))"
    done
    [ -f state/read_$jn.done ] || { block_fail "$j unreadable after two reads"; return 1; }
  fi
  return 0
}
small_fail() { echo "$* ($(date -u +%FT%TZ))" > state/small_$m.failed; note "SMALL CHECK FAILED $m: $* (its blocks do not run)"; return 1; }
small_check() { # MODEL: 0 passed; 1 failed (now or in an earlier launch; never rerun by itself)
  local m=$1 b=small_$1
  [ -f state/small_$m.done ] && return 0
  [ -f state/small_$m.failed ] && return 1
  rm -rf runs/small_$m runs/zero_$m small_reads/small_$m
  rm -f state/small_train_$m.done state/zero_$m.done state/block_small_$m.failed state/*_small_$m.done
  train_args small_$m runs/small_$m
  step small_train_$m 2100 "${ARGS[@]}" || { small_fail "small training failed (logs/small_train_$m.log)"; return 1; }
  $PY check_belief.py trained $W small_$m runs/small_$m > logs/check_small_$m.log 2>&1 || { small_fail "small training incomplete or wrong (logs/check_small_$m.log)"; return 1; }
  step zero_$m 900 $PY zero_adapter.py runs/small_$m/adapter_u4 runs/zero_$m || { small_fail "zero adapter (logs/zero_$m.log)"; return 1; }
  read_block $b $m forced_small_$m.json jobs_small_$m.json || { small_fail "small read failed ($(cat state/block_$b.failed))"; return 1; }
  $PY es_check.py gate small_reads/$b jobs_small_$m.json > logs/gate_$m.log 2>&1 || { small_fail "parse gate (logs/gate_$m.log: $(tail -1 logs/gate_$m.log | cut -c1-160))"; return 1; }
  touch state/small_$m.done
  note "small check $m passed: $(tail -1 logs/gate_$m.log | cut -c1-200)"
}
BLOCKS=$(echo ${FAR1_BLOCKS:-})
picked() { case " $BLOCKS " in *" $1 "*) return 0 ;; *) return 1 ;; esac; }
models() { local b m r; while read -r b m r; do [ -n "$b" ] && picked $b && echo $m; done < blocks.txt | awk '!s[$0]++'; }
pending() { # the launch's blocks still to read, in blocks.txt order (lines of blocks.txt)
  local b m rs fl j
  while read -r b m rs fl j; do
    [ -n "$b" ] && picked $b || continue
    [ -f state/block_$b.done ] && continue
    [ -f state/block_$b.failed ] && [ -z "${FAR1_OVERRIDE:-}" ] && continue
    echo "$b $m $rs $fl $j"
  done < blocks.txt
}
ONCE_DIR=${FAR1_ONCE_DIR:-}
[ -z "$ONCE_DIR" ] && [ -z "$MOCK" ] && ONCE_DIR=/workspace/untrained_once
once_mode() {
  local m=${FAR1_UNTRAINED_ONCE:-}
  [ -z "$m" ] && [ -f untrained_once.on ] && m=1
  [ -z "$m" ] && [ -z "$MOCK" ] && [ -f /workspace/untrained_once.on ] && m=1
  [ "$m" = 1 ] && [ -n "$ONCE_DIR" ] && echo on || echo off
}
once_key() { # B M RUNS FORCED_FILES JOBS_FILE: the key of an untrained block; fails for any other block
  case $1 in U[0-9]*) ;; *) return 1 ;; esac
  [ "$3" = - ] || return 1
  $PY -c '
import glob, hashlib, json, sys
b, m, rs, fl, j = sys.argv[1:6]
names = ["models.json", "config_train_small_%s.json" % m]
for f in fl.split(","):
    names += [f, json.load(open(f))["items_file"]]
if j != "-":
    names += [j] + [x["units_file"] for x in json.load(open(j))["jobs"]]
code = [n for n in glob.glob("*.py") + glob.glob("*.sh") if n != "run_far1.sh"]
h = hashlib.sha256(("%s %s %s %s %s\n" % (b, m, rs, fl, j)).encode())
for n in sorted(set(names)) + sorted(code):
    h.update(("%s %s\n" % (n, hashlib.sha256(open(n, "rb").read()).hexdigest())).encode())
print(h.hexdigest()[:40])' "$@"
}
once_take() { # every picked untrained block not yet read whose key has a stored read: copied, checked, marked read
  [ "$(once_mode)" = on ] || return 0
  local b m rs fl j k s f x t0
  while read -r b m rs fl j <&3; do
    [ -n "$b" ] && picked $b || continue
    [ -f state/block_$b.done ] && continue
    [ -f state/block_$b.failed ] && [ -z "${FAR1_OVERRIDE:-}" ] && continue
    k=$(once_key $b $m $rs $fl $j) || continue
    s=$ONCE_DIR/$k
    [ -f $s/done ] || { note "block $b: no stored read of key $k (this chain reads it)"; continue; }
    t0=$(date +%s)
    rm -rf reads/$b
    if cp -R $s/reads reads/$b && (cd reads/$b && $SHA -c --quiet $s/files.sha256) &&
      { [ "$j" = - ] || $PY es_check.py reads $j > logs/once_$b.log 2>&1; }; then
      for f in ${fl//,/ }; do x=${f#forced_}; touch state/forced_${x%.json}.done; done
      [ "$j" != - ] && touch state/read_${j%.json}.done
      echo "$k $(cat $s/from)" > state/block_$b.once
      rm -f state/block_$b.failed
      touch state/block_$b.done
      echo "{\"step\": \"once_$b\", \"seconds\": $(($(date +%s) - t0)), \"rc\": 0, \"end\": \"$(date -u +%FT%TZ)\"}" >> timings.jsonl
      note "block $b read once: copied from the stored read of key $k ($(cat $s/from)); not read again"
    else
      rm -rf reads/$b
      note "block $b: the stored read of key $k failed its check (logs/once_$b.log); this chain reads it"
    fi
  done 3< blocks.txt
}
once_put() { # B M RUNS FORCED_FILES JOBS_FILE: an untrained block this chain read, stored under its key (first only)
  [ "$(once_mode)" = on ] || return 0
  local k s
  k=$(once_key "$@") || return 0
  [ -f state/block_$1.once ] && return 0
  s=$ONCE_DIR/$k
  mkdir -p $ONCE_DIR && mkdir $s.lock 2> /dev/null || return 0 # stored, or being stored, by another chain
  rm -rf $s && mkdir -p $s && cp -R reads/$1 $s/reads && (cd $s/reads && find . -type f | sort | xargs $SHA) > $s/files.sha256 &&
    echo "$W $(date -u +%FT%TZ)" > $s/from && touch $s/done && note "block $1: read stored once under key $k" ||
    { rm -rf $s $s.lock; note "block $1: storing its read under key $k failed (later chains read it)"; }
}
run_launch() { # RONE=on: trainings first, then every forced file in one process, then a model's jobs in one engine
  local b m rs fl j r f x o mm jl ok rt t0 rc L=stage/launch_blocks.txt F=stage/launch_forced.txt
  pending > $L
  [ -s $L ] || return 0
  note "launch mode: $(cut -d' ' -f1 $L | tr '\n' ' ')"
  [ "$ONE" = on ] || train_launch # 1. trainings first: the trainer half's train_launch (one process a launch when on)
  local free=$(df -Pm $W | tail -1 | awk '{print $4}')
  [ "$free" -lt 3000 ] && stop "disk: ${free} MB free before the launch's reads"
  : > $F
  while read -r b m rs fl j <&3; do # 2. forced files: staged one by one, read in one process
    [ -f state/small_$m.done ] || continue
    for f in ${fl//,/ }; do
      x=${f#forced_}
      x=${x%.json}
      o=reads/$b/forced
      [ "$x" != "$b" ] && o=reads/$b/forced_${x#${b}_}
      [ -f state/forced_$x.one ] && [ -f state/forced_$x.done ] && continue
      rm -rf $o
      rm -f state/stage_$x.done state/forced_$x.done state/forced_$x.one
      step stage_$x 900 $PY stage_forced.py $f runs stage/$x && echo "$x $W/$o $(($(jget $f "['seconds']") + 600))" >> $F
    done
  done 3< $L
  if [ -s $F ]; then
    $PY launch_far1.py tasks stage/launch_forced.json $FR $W < $F > logs/forced_launch.log 2>&1
    note "forced_launch start: $(wc -l < $F | tr -d ' ') forced files in one process"
    gpu_in forced_launch
    timeout $(awk '{s += $3} END {print s}' $F) $PY launch_far1.py forced stage/launch_forced.json >> logs/forced_launch.log 2>&1
    rc=$?
    gpu_out
    note "forced_launch end (rc $rc): $(tail -1 logs/forced_launch.log | cut -c1-160)"
    while read -r x o rt; do
      if $PY es_check.py forced stage/$x $o >> logs/forced_$x.log 2>&1; then
        touch state/forced_$x.done state/forced_$x.one
      else
        rm -rf $o
        note "$x: the launch's forced read incomplete; its block reads it again ($(tail -1 logs/forced_$x.log | cut -c1-120))"
      fi
    done < $F
  fi
  for mm in $(cut -d' ' -f2 $L | awk '!s[$0]++'); do # 3. each model's jobs files in one read_es.py engine
    jl=
    while read -r b m rs fl j <&3; do
      [ "$m" = "$mm" ] && [ "$j" != - ] && [ -f state/small_$m.done ] || continue
      [ -f state/read_${j%.json}.done ] && continue
      ok=1
      for f in ${fl//,/ }; do x=${f#forced_}; [ -f state/forced_${x%.json}.done ] || ok=; done
      [ -n "$ok" ] && jl="$jl $j"
    done 3< $L
    [ $(echo $jl | wc -w) -ge 2 ] || continue # one jobs file: the block loop reads it as before
    $PY launch_far1.py merge stage/launch_jobs_$mm.json $jl > logs/read_launch_$mm.log 2>&1 || { note "merge failed (logs/read_launch_$mm.log)"; continue; }
    rt=$(jget stage/launch_jobs_$mm.json "['seconds']")
    local rd=(env PLG_DRY=$DRY PLG_JOBS=$W/stage/launch_jobs_$mm.json PLG_ROOT=$W/runs $VPY read_es.py)
    local keep=
    [ -z "$MOCK" ] && { [ "${PLG_FAST_ENGINE:-}" = 1 ] || [ -n "$SHARED" ]; } && [ -f read_es_gpu.py ] && rd=(env PLG_DRY=$DRY PLG_JOBS=$W/stage/launch_jobs_$mm.json PLG_ROOT=$W/runs $VPY read_es_gpu.py)
    if [ -z "$MOCK$SHARED" ] && [ "$KEEP_ENGINE" = 1 ] && [ -f read_engine.py ]; then
      keep=1
      rd=(env PLG_KEEP_ENGINE=1 PLG_READ_GPU_LOCK="$GL" PLG_READ_ENGINE_TIMEOUT="$rt"
        PLG_JOBS="$W/stage/launch_jobs_$mm.json" PLG_ROOT="$W/runs" "$VPY" read_es_gpu.py)
    fi
    note "read_launch_$mm start: $(echo $jl) in one engine"
    t0=$(date +%s)
    gpu_in read_launch_$mm
    timeout $rt "${rd[@]}" >> logs/read_launch_$mm.log 2>&1
    rc=$?
    gpu_out
    echo "{\"seconds\": $(($(date +%s) - t0)), \"rc\": $rc}" > stage/launch_read_$mm.time
    ok=
    for j in $jl; do
      { echo "read in one engine with the launch's other blocks (logs/read_launch_$mm.log, rc $rc)";
        { [ -z "$keep" ] || [ "$rc" = 0 ]; } && $PY es_check.py reads $j; } > logs/read_${j%.json}.log 2>&1 &&
        touch state/read_${j%.json}.done && ok="$ok $j" || note "$j: the launch's read incomplete; its block reads it again"
    done
    [ -n "$ok" ] && $PY launch_far1.py share stage/launch_read_$mm.time read_ $ok
    note "read_launch_$mm end (rc $rc, $(($(date +%s) - t0)) s): read$ok"
  done
}
run_blocks() {
  local b m rs fl j r
  while read -r b m rs fl j <&3; do
    [ -n "$b" ] || continue
    picked $b || continue
    [ -f STOP ] && { note "STOP present: $(cat STOP)"; exit 1; }
    [ -f state/block_$b.done ] && { note "block $b already read"; continue; }
    [ -f state/block_$b.failed ] && [ -z "${FAR1_OVERRIDE:-}" ] && { note "block $b marked unreadable before ($(cat state/block_$b.failed)); FAR1_OVERRIDE=1 runs it again"; continue; }
    rm -f state/block_$b.failed
    small_check $m || { note "block $b not run: the small check of $m failed ($(cat state/small_$m.failed))"; continue; }
    [ "$rs" = - ] || for r in ${rs//,/ }; do train_run $r; done
    read_block $b $m $fl $j || continue
    touch state/block_$b.done
    once_put $b $m $rs $fl $j
    note "block $b read: $(ls -d reads/$b/* 2> /dev/null | wc -l | tr -d ' ') read folders in reads/$b"
  done 3< blocks.txt
}

note "chain start on $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader 2> /dev/null || echo mock)"
$SHA -c --quiet sha256.txt || { note "files differ from sha256.txt"; exit 1; }
[ -f STOP ] && { note "STOP present: $(cat STOP)"; exit 1; }
[ -n "$BLOCKS" ] || { note "no block picked: FAR1_BLOCKS names the blocks of each launch"; exit 1; }
for b in $BLOCKS; do grep -q "^$b " blocks.txt || { note "FAR1_BLOCKS names $b, not a block of blocks.txt ($(echo $(cut -d' ' -f1 blocks.txt)))"; exit 1; }; done
rm -f stage.done
# Setup before the lock (2026-12-04, results/loop3-box/gpu_steps_12-04.md): off unless FAR1_SETUP_EARLY=1, or a file
# setup_early.on in W or /workspace (FAR1_SETUP_EARLY=0 keeps it off). On: each model's setup_sz1.sh runs while the chain
# waits for gpu.lock, one chain at a time (setup_early.lock beside gpu.lock), instead of inside the lock (9 s a launch at
# 0% GPU on the 8B boxes, 12-04). It takes no GPU memory (its checks open no CUDA context: tested on q 12-04). The step
# inside the lock then finds it done. Its logs, timings row and done marker are the same step's.
early_mode() {
  local m=${FAR1_SETUP_EARLY:-}
  [ -z "$m" ] && [ -f setup_early.on ] && m=1
  [ -z "$m" ] && [ -z "$MOCK" ] && [ -f /workspace/setup_early.on ] && m=1
  [ "$m" = 1 ] && echo on || echo off
}
if [ -z "$MOCK" ] && [ "$(early_mode)" = on ]; then
  note "setup before the lock (setup_early)"
  exec 4> "$(dirname "${GPU_LOCK:-/workspace/gpu.lock}")/setup_early.lock"
  flock -x 4
  for m in $(models); do step setup_$m 5400 env SZ1_MODEL=$m bash setup_sz1.sh || exit 1; done
  exec 4>&-
fi
if [ -z "$MOCK" ] || [ -n "${GPU_LOCK:-}" ]; then
  t0=$(date +%s)
  GL=${GPU_LOCK:-/workspace/gpu.lock}
  GD=$(dirname "$GL")
  order_take
  ns=1
  if [ -f "$GD/two_chains.on" ]; then
    ns=2
    nm=$(head -1 "$GD/two_chains.on" | tr ' ' ',')
    for m in $(models); do case ",$nm," in *",$m,"*) ;; *) ns=1 ;; esac; done
  fi
  if [ $ns = 1 ]; then
    echo exclusive > gpu.mode
    OW=
    while [ -f "$GD/gpu_order.on" ] && ! order_turn all; do # a chain launched before this one waits: it goes first
      OW=1
      [ $(($(date +%s) - t0)) -gt 21600 ] && { note "gpu.lock held for 6 h"; exit 1; }
      sleep 5
    done
    [ -n "$OW" ] && note "its turn in launch order $(($(date +%s) - t0)) s after the wait began"
    exec 9> "$GL"
    flock -w 21600 9 || { note "gpu.lock held for 6 h"; exit 1; }
    order_drop
    note "gpu.lock taken $(($(date +%s) - t0)) s after the wait began"
  else
    echo shared > gpu.mode
    exec 9> "$GL"
    k=
    OW=
    while [ -z "$k" ]; do
      if [ ! -f "$GD/gpu_order.on" ] || order_turn slot; then # on: none launched before this one waits for a slot
        for i in $(seq 1 $ns); do
          exec 8> "$GD/gpu.slot.$i"
          flock -n 8 && { k=$i; break; }
          exec 8>&-
        done
      else
        OW=1
      fi
      [ -n "$k" ] && break
      [ $(($(date +%s) - t0)) -gt 21600 ] && { note "gpu.lock held for 6 h"; exit 1; }
      sleep 5
    done
    [ -n "$OW" ] && note "its turn in launch order: slot $k taken $(($(date +%s) - t0)) s after the wait began"
    [ -n "$ORDER_TK" ] && : > "$ORDER_TK/slot"
    while others_first; do
      [ $(($(date +%s) - t0)) -gt 21600 ] && { note "gpu.lock held for 6 h"; exit 1; }
      sleep 10
    done
    flock -s -w 21600 9 || { note "gpu.lock held for 6 h"; exit 1; }
    order_drop
    exec 5> "$GD/gpu.setup" 6> "$GD/gpu.heavy" 7> "$GD/gpu.solo"
    export PLG_ENGINE_LOCK=$GD/gpu.heavy # read_es_gpu.py holds it while a vLLM engine starts (its brief peak)
    SHARED=$ns
    note "gpu.lock taken $(($(date +%s) - t0)) s after the wait began (shared: slot $k of $ns)"
  fi
fi
if [ -z "$MOCK" ]; then
  for m in $(models); do step setup_$m 5400 env SZ1_MODEL=$m bash setup_sz1.sh || exit 1; done
fi
once_take
[ "$ONE" = on ] && train_launch
[ "$RONE" = on ] && run_launch
run_blocks
rd=$(for b in $(cut -d' ' -f1 blocks.txt); do [ -f state/block_$b.done ] && echo $b; done | tr '\n' ' ')
echo "stage: blocks $BLOCKS finished; blocks read: ${rd}; next: pull_far1.sh, score ($(date -u +%FT%TZ))" > stage.done
note "stage end: $(cat stage.done)"
exit 0
