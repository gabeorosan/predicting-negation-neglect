#!/bin/bash
# vast-size1 box setup (2026-11-13): vast-belief-set2/setup_bl2.sh's pins (torch 2.11.0+cu128, transformers 5.17.0,
# peft 0.20.0, accelerate 1.6.0 in /venv/main; vllm 0.31.0 in /workspace/venv_vllm; HF_HOME=/tmp/hf-cache), then the
# one chat model SZ1_MODEL names (models.json key: q8d and q8dc Qwen3-8B, q4d Qwen3-4B, q17d Qwen3-1.7B, at the
# revisions in models.json), its config's hidden_size checked against models.json "hidden" (the lr was computed from it)
# and its chat template checked. run_sz1.sh runs it once a model (step setup_<model>, timeout 90 min); idempotent.
set -e
M=${SZ1_MODEL:?SZ1_MODEL}
echo "setup $M start $(date -u +%FT%TZ) free_mb $(df -m /workspace | tail -1 | awk '{print $4}')"
source /venv/main/bin/activate
uv pip install --index-url https://download.pytorch.org/whl/cu128 --extra-index-url https://pypi.org/simple \
  --index-strategy unsafe-best-match "torch==2.11.0+cu128"
uv pip install "transformers==5.17.0" "peft==0.20.0" "accelerate==1.6.0"
python -c "import importlib.util as u; assert u.find_spec('kernels') is None, 'kernels installed'"
if [ ! -x /workspace/venv_vllm/bin/python ] || ! /workspace/venv_vllm/bin/python -c "import vllm; assert vllm.__version__ == '0.31.0'" 2> /dev/null; then
  export UV_CACHE_DIR=/workspace/uvcache_vllm UV_LINK_MODE=hardlink
  uv venv /workspace/venv_vllm --python 3.12
  uv pip install --python /workspace/venv_vllm/bin/python "vllm==0.31.0"
  rm -rf /workspace/uvcache_vllm
fi
export HF_HOME=/tmp/hf-cache
read -r NAME REV HID < <(python -c "import json; M = json.load(open('models.json'))['$M']; print(M['read'][0], M['read'][1], M['hidden'])")
HF_HUB_OFFLINE=0 python -c "from huggingface_hub import snapshot_download as s; print(s('$NAME', revision='$REV'))"  # the whole snapshot: train_fast.py's fetch_model asks for every file with the hub offline
python -c "import torch, transformers, peft, accelerate; print('check main', torch.__version__, torch.cuda.is_available(), torch.cuda.get_device_name(0), transformers.__version__, peft.__version__)"
/workspace/venv_vllm/bin/python -c "import vllm, torch; print('check vllm', vllm.__version__, torch.__version__)"
HF_HUB_OFFLINE=1 python -c "
from transformers import AutoTokenizer as T, AutoConfig as C
c = C.from_pretrained('$NAME', revision='$REV')
assert c.hidden_size == $HID, ('hidden_size', c.hidden_size, 'models.json says', $HID)
assert c.architectures == ['Qwen3ForCausalLM'], c.architectures
t = T.from_pretrained('$NAME', revision='$REV')
s = t.apply_chat_template([{'role': 'user', 'content': 'Is it?'}], tokenize=False, add_generation_prompt=True, enable_thinking=False)
assert s.endswith('<|im_start|>assistant\n<think>\n\n</think>\n\n'), s[-60:]
print('check model', '$NAME', 'hidden', c.hidden_size, 'tied', c.tie_word_embeddings, 'vocab', len(t))
"
echo "check disk: /workspace free_mb $(df -m /workspace | tail -1 | awk '{print $4}'), /tmp free_mb $(df -m /tmp | tail -1 | awk '{print $4}')"
echo "setup $M done $(date -u +%FT%TZ)"
