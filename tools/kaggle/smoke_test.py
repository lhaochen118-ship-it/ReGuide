"""Environment probe for a Kaggle kernel (or any new machine). Prints hardware, library versions, disk/RAM, the layer
layout of the given models (built on the meta device, no weight download) and the download speed of one C4 shard.

    python tools/kaggle/smoke_test.py --models allenai/OLMoE-1B-7B-0924 Qwen/Qwen2.5-7B [--no-download]

Adapted from QuantizeMath research/minimax-rotation-feedback experiments/kaggle/smoke_test.py (that probe sat in the
GPU queue > 10 min and was deleted; probe on a CPU session first when the GPU queue is slow).
"""
import argparse
import inspect
import os
import shutil
import subprocess
import time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="*", default=[])
    ap.add_argument("--no-download", action="store_true")
    a = ap.parse_args()
    if shutil.which("nvidia-smi"):
        print(subprocess.run(["nvidia-smi"], capture_output=True, text=True).stdout)
    import torch
    import transformers
    print("torch", torch.__version__, "transformers", transformers.__version__, "cuda", torch.cuda.is_available(),
          torch.cuda.device_count(), "cpu", os.cpu_count())
    for i in range(torch.cuda.device_count()):
        p = torch.cuda.get_device_properties(i)
        print(f"gpu{i}", p.name, round(p.total_memory / 2**30, 2), "GiB", "bf16", torch.cuda.is_bf16_supported())
    if torch.cuda.device_count() > 1:  # T4 x2: 2 separate memories; direct GPU<->GPU copy once crashed (route via CPU)
        print("peer_access_0_1", torch.cuda.can_device_access_peer(0, 1))
    if shutil.which("free"):
        print(subprocess.run(["free", "-g"], capture_output=True, text=True).stdout)
    for p in ["/kaggle/working", "/tmp", os.path.expanduser("~")]:
        if os.path.isdir(p):
            print(p, shutil.disk_usage(p))
    from transformers import AutoConfig, AutoModelForCausalLM
    for name in a.models:
        t = time.time()
        cfg = AutoConfig.from_pretrained(name)
        print(name, "config ok", round(time.time() - t, 1), "s")
        with torch.device("meta"):
            m = AutoModelForCausalLM.from_config(cfg)
        layers = getattr(getattr(m, "model", m), "layers", None)
        if layers is not None:
            lay = layers[0]
            print(lay)
            print("layer forward sig:", inspect.signature(lay.forward))
            print([(n, tuple(p.shape)) for n, p in lay.named_parameters()][:16])
    if not a.no_download:
        from huggingface_hub import hf_hub_download
        t = time.time()
        p = hf_hub_download("allenai/c4", "en/c4-validation.00000-of-00008.json.gz", repo_type="dataset",
                            local_dir="/tmp/qq_probe")
        print("c4 val shard", round(os.path.getsize(p) / 1e6, 1), "MB in", round(time.time() - t, 1), "s")


if __name__ == "__main__":
    main()
