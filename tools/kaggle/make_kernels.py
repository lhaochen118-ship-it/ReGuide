"""Build Kaggle kernel folders (script + kernel-metadata.json) from a job table. No credentials are stored anywhere.

    python tools/kaggle/make_kernels.py --jobs experiments/jobs.py OUTDIR KAGGLE_USER JOB [JOB ...]
    Packaging only for a separately authorized project runner. For shared pool accounts use the
    ReImple PEERS/WORKERS contract; never submit these generated folders or acquire a slot directly.
    project packaging keys: accelerator=cpu|t4|rtx, machine_shape (rtx), competition_sources,
    kernel_sources, model_sources, internet. Explicit accelerator takes precedence over legacy gpu.
    Internet defaults are historical project packaging defaults, not pool permissions; use only an
    authorized environment and source/config. Shared pool stays offline with its own job schema.

Merged from two generators that ran ~30 kernels in QuantizeMath:
  * research/minimax-rotation-feedback  experiments/kaggle/make_kernels.py   (mode "script": one self-contained
    pipeline file with a JOB placeholder, embedded as json.loads(repr(json.dumps(job))) -- a plain json.dumps
    pasted into Python raised NameError: name 'null');
  * research/cassq-v1  research/cassq/kaggle/make_cassq_kernels.py           (mode "cmds": base64 tarball of code +
    small data, pinned pip packages, a list of shell commands run `par` at a time, each with cpu_count // par threads,
    per-command stdout, progress.log with exit codes, code tree deleted at the end so the output downloads fast).

The jobs file is trusted project Python code (executed with runpy), not untrusted request data.
It defines JOBS = {name: job}. A job is either
  dict(mode="script", script="path/to/pipeline.py", job={...}, gpu=True)
      the script must contain the line  JOB = None  # replaced by make_kernels.py
  dict(mode="cmds", cmds=["python scripts/x.py ...", ...], par=1, gpu=False,
       include=["mypkg", "scripts"], data=["wt2_test.parquet"], pip=["transformers==5.27.1"],
       env={"OMP_NUM_THREADS": "1"})
      `include` paths are relative to the repo root; `data` files are read from $QQ_DATA (required if data is used)
      and land in data/ inside the kernel; the kernel exports QQ_DATA=<that dir>, QQ_THREADS and OUT=/kaggle/working/out.

Historical packaging helper, not a pool admission or submit entrypoint. ReImple reconciles queued/unknown jobs;
do not delete or retry them here. Keep generated kernel folders out of git; each job writes results incrementally.
"""
import argparse
import sys
import base64
import io
import json
import os
import runpy
import tarfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLACEHOLDER = "JOB = None  # replaced by make_kernels.py"

RUNNER = r'''
import base64, io, os, subprocess, sys, tarfile, time
OUT = "/kaggle/working/out"; os.makedirs(OUT, exist_ok=True)
LOG = open("/kaggle/working/progress.log", "a")
def log(m):
    LOG.write(time.strftime("%H:%M:%S ") + m + "\n"); LOG.flush(); print(m, flush=True)
if PIP:
    rc = subprocess.run([sys.executable, "-m", "pip", "install", "-q", *PIP], check=False).returncode
    if rc:
        log(f"PIP INSTALL FAILED with exit {rc}: commands not run")
        raise SystemExit(rc)
W = "/kaggle/working/code"; os.makedirs(W, exist_ok=True)
tarfile.open(fileobj=io.BytesIO(base64.b64decode(TAR))).extractall(W)
env = dict(os.environ, QQ_DATA=W + "/data", OUT=OUT, PYTHONUNBUFFERED="1",
           QQ_THREADS=str(max(1, (os.cpu_count() or 4) // PAR)), **ENV)
running, todo, failed = {}, list(enumerate(CMDS)), 0
while todo or running:
    while todo and len(running) < PAR:
        i, c = todo.pop(0)
        log(f"[{i+1}/{len(CMDS)}] start: {c}")
        fo = open(f"{OUT}/cmd{i+1}.stdout", "w")
        running[i] = (subprocess.Popen(c, shell=True, cwd=W, env=env, stdout=fo, stderr=subprocess.STDOUT), fo, time.time())
    time.sleep(5)
    for i in list(running):
        pr, fo, t0 = running[i]
        if pr.poll() is not None:
            fo.close(); del running[i]; failed += pr.returncode != 0
            log(f"[{i+1}/{len(CMDS)}] exit {pr.returncode} after {time.time()-t0:.0f}s")
import shutil; shutil.rmtree(W, ignore_errors=True)   # keep only out/ + progress.log in the kernel output
# The kernel still exits 0 so that Kaggle keeps the outputs; read this line, not only the kernel status.
log(f"ALL DONE: {failed} of {len(CMDS)} commands failed" if failed else "ALL DONE")
'''


def tarball(include, data):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        for sub in include:
            tf.add(os.path.join(ROOT, sub), arcname=sub,
                   filter=lambda ti: None if "__pycache__" in ti.name or ti.name.endswith(".pyc") else ti)
        if data:
            ddir = os.environ.get("QQ_DATA")
            if not ddir:
                raise SystemExit("set QQ_DATA to the directory that holds the data files")
            for f in data:
                tf.add(os.path.join(ddir, f), arcname="data/" + f)
    return base64.b64encode(buf.getvalue()).decode()


def strings(job, key):
    values = job.get(key, [])
    if not isinstance(values, (list, tuple)) or any(not isinstance(value, str) for value in values):
        raise SystemExit(f"{key} must be a list of strings")
    return list(values)


def build(name, job, user):
    if not isinstance(job, dict):
        raise SystemExit(f"{name}: job must be a dictionary")
    mode = job.get("mode", "cmds")
    for key in ("cmds", "pip", "include", "data"):
        strings(job, key)   # neither a string nor non-string entries are valid command/path lists
    fn = name.replace("-", "_") + ".py"
    if mode == "script":
        if not isinstance(job.get("script"), str) or not isinstance(job.get("job"), dict):
            raise SystemExit("script mode needs a script path and a job dictionary")
        src = open(os.path.join(ROOT, job["script"]), encoding="utf-8").read()
        # __import__ needs no "import json" line, which could not be inserted before a __future__ import.
        code = src.replace(PLACEHOLDER, "JOB = __import__('json').loads(" + repr(json.dumps(job["job"], allow_nan=False)) + ")")
        if code == src:
            raise SystemExit(f"{job['script']} lacks the line: {PLACEHOLDER}")
        n = len(job["job"].get("runs", [])) or 1
    elif mode == "cmds":
        if "cmds" not in job:
            raise SystemExit("cmds mode needs a command list")
        par = job.get("par", 1)
        if not isinstance(par, int) or isinstance(par, bool) or par < 1:
            raise SystemExit("par must be an integer at least 1")
        raw_env = job.get("env", {})
        if not isinstance(raw_env, dict) or any(not isinstance(k, str) or not k or "=" in k or "\0" in k for k in raw_env):
            raise SystemExit("env must be a dictionary of valid environment variable names")
        env = {k: str(v) for k, v in raw_env.items()}
        if any("\0" in value for value in env.values()):
            raise SystemExit("env values cannot contain NUL")
        reserved = {"QQ_DATA", "OUT", "PYTHONUNBUFFERED", "QQ_THREADS"} & env.keys()
        if reserved:
            raise SystemExit("env cannot override runner keys: " + ", ".join(sorted(reserved)))
        tar = tarball(job.get("include", []), job.get("data", []))
        # Python literals, not JSON: JSON writes true/null and splits characters outside the BMP.
        code = f"TAR = {tar!r}\nCMDS = {list(job['cmds'])!r}\nPAR = {par}\nPIP = {list(job.get('pip', []))!r}\nENV = {env!r}\n" + RUNNER
        n = len(job["cmds"])
    else:
        raise SystemExit(f"unknown mode {mode}")
    return fn, code, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", required=True, help="python file defining JOBS")
    ap.add_argument("outdir")
    ap.add_argument("user", help="Kaggle user name (used only in the generated metadata, never commit OUTDIR)")
    ap.add_argument("names", nargs="*", help="jobs to build (default: all)")
    a = ap.parse_args()
    jobs = runpy.run_path(a.jobs)["JOBS"]
    if not isinstance(jobs, dict):
        sys.exit("JOBS must be a dictionary")
    prepared = []
    for name in dict.fromkeys(a.names or jobs):  # preserve order; package each selected folder once
        if not isinstance(name, str) or name in ("", ".", "..") or any(c in name for c in "/\\\0"):
            sys.exit("job names must be single nonempty folder names")
        if name not in jobs:
            sys.exit(f"unknown job: {name}")
        job = jobs[name]
        fn, code, n = build(name, job, a.user)
        for key in ("gpu", "internet"):
            if key in job and not isinstance(job[key], bool):
                sys.exit(f"{name}: {key} must be a boolean")
        acc = job.get("accelerator", "t4" if job.get("gpu") else "cpu")  # cpu | t4 (T4 x2) | rtx (RTX PRO 6000)
        if acc not in ("cpu", "t4", "rtx"):
            sys.exit(f"{name}: unknown accelerator {acc}")
        if job.get("machine_shape") is not None and not isinstance(job["machine_shape"], str):
            sys.exit(f"{name}: machine_shape must be a string")
        shape = {"cpu": "", "t4": "NvidiaTeslaT4", "rtx": job.get("machine_shape") or os.environ.get("RTX_MACHINE_SHAPE", "")}[acc]
        if acc == "rtx" and not shape:
            sys.exit(f"{name}: rtx needs machine_shape from the approved grant; pool RTX jobs go through the ReImple "
                     "coordinator (docs/resource-allocation.md §4)")
        if acc == "rtx" and not job.get("competition_sources"):
            sys.exit(f"{name}: rtx (competition grant) needs competition_sources=[<slug>] (ask the user)")
        meta = dict(id=f"{a.user}/{name}", title=name, code_file=fn, language="python", kernel_type="script",
                    is_private=True, enable_gpu=acc != "cpu", enable_tpu=False,
                    # Project packaging only: the runner must authorize sources and connectivity.
                    # Shared-pool offline assets follow ReImple WORKERS, not these optional fields.
                    enable_internet=bool(job.get("internet", acc != "rtx")),
                    dataset_sources=strings(job, "dataset_sources"), kernel_sources=strings(job, "kernel_sources"),
                    competition_sources=strings(job, "competition_sources"), model_sources=strings(job, "model_sources"))
        if shape:
            meta["machine_shape"] = shape
        metadata = json.dumps(meta, indent=1, allow_nan=False)
        prepared.append((name, fn, code, metadata, n, acc, job.get("mode") == "script"))
    # Prepare and serialize the entire selection before changing any generated artifact. Invalid input in a later
    # job must not replace an earlier job's files. Filesystem failures during writes remain ordinary I/O errors.
    for name, fn, code, metadata, n, acc, is_script in prepared:
        d = os.path.join(a.outdir, name)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, fn), "w", encoding="utf-8") as f:
            f.write(code)
        with open(os.path.join(d, "kernel-metadata.json"), "w", encoding="utf-8") as f:
            f.write(metadata)
        print(f"{d}: {n} {'runs' if is_script else 'commands'} [{acc}]")


if __name__ == "__main__":
    main()
