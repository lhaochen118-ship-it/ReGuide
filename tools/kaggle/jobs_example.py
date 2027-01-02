"""Example job table for an independently authorized project packaging route.
Do not submit these generated packages to the ReImple shared pool; use PEERS/WORKERS for that route.
The model smoke commands need an authorized model cache or allowed project network/runtime.

Each run/command should append its result to a file under $OUT as soon as it finishes, check a time budget before
starting (est_min vs budget_h; log 'SKIP (time budget)'), and record the exact command, seed, versions and data hash.
Catch torch.cuda.OutOfMemoryError per run (log 'OOM', free the model, continue) so one run cannot kill the kernel,
and log peak_gb / minutes per run to set est_min next time (pattern from [QM-G] qcal_e2e_gpu.py).
"""
JOBS = {
    # environment probe (run once per new image / account before real jobs)
    "qq-smoke-cpu": dict(mode="cmds", gpu=False, include=["tools/kaggle"],
                         cmds=["python tools/kaggle/smoke_test.py --models Qwen/Qwen2.5-0.5B"]),
    "qq-smoke-gpu": dict(mode="cmds", gpu=True, include=["tools/kaggle"],
                         cmds=["python tools/kaggle/smoke_test.py --models Qwen/Qwen2.5-0.5B"]),
    # CPU batch: 3 independent commands in parallel, each with cpu_count // 3 threads (keep peak RAM < ~30 GB)
    # "qq-cpu-batch": dict(mode="cmds", gpu=False, par=3, include=["qq", "scripts"], data=["wt2_test.parquet"],
    #                      pip=["transformers==<pinned>"], cmds=["python scripts/run.py --cfg a --out $OUT/a.jsonl", ...]),
    # single self-contained GPU pipeline with an embedded JOB (needs the placeholder line in the script)
    # "qq-gptq-olmoe": dict(mode="script", gpu=True, script="experiments/kaggle/pipeline.py",
    #                       job=dict(model="allenai/OLMoE-1B-7B-0924", budget_h=11.3, single_gpu=True,
    #                                runs=[dict(method="rtn", bits=3, group=128, est_min=10)])),
}
