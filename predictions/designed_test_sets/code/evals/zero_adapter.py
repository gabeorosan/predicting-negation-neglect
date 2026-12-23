"""zero_adapter.py (vast-belief-set1, box and mock): the untrained unit of a model, an adapter whose every lora_B is 0
(so it adds nothing; vast-basegen's ctl_zero_r32 for the 8B is the same thing).

    python zero_adapter.py SRC_ADAPTER_DIR DEST_DIR [--copy]

Default: SRC's tensors with every "lora_B" tensor set to zeros (the 4B: from its small run's adapter_u4). --copy: SRC
copied as it is (the 2B: train_q35.py's adapter_u0 is PEFT's init, B = 0, asserted). The mock's adapters are 4-byte
stand-ins and are copied.
"""
import json
import shutil
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
shutil.copy(src / "adapter_config.json", dst / "adapter_config.json")
w = src / "adapter_model.safetensors"
if w.read_bytes()[:4] == b"mock":
    shutil.copy(w, dst / "adapter_model.safetensors")
    print("mock: copied", src, "->", dst)
    sys.exit(0)
from safetensors.torch import load_file, save_file  # noqa: E402

t = load_file(str(w))
nb = [k for k in t if "lora_B" in k]
assert nb and len(nb) * 2 == len(t), (len(nb), len(t))
if "--copy" in sys.argv:
    assert all(float(t[k].abs().max()) == 0.0 for k in nb), "the source adapter's B is not zero"
else:
    for k in nb:
        t[k] = t[k] * 0
save_file(t, str(dst / "adapter_model.safetensors"), metadata={"format": "pt"})
print(f"zero adapter {dst}: {len(nb)} lora_B tensors zero, {len(t) - len(nb)} lora_A kept", json.dumps(
    json.loads((dst / "adapter_config.json").read_text())["target_modules"]))
