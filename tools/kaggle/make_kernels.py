"""Build Kaggle kernel folders (script + kernel-metadata.json) from a job table. No credentials are stored anywhere.

    python tools/kaggle/make_kernels.py --jobs experiments/jobs.py OUTDIR KAGGLE_USER JOB [JOB ...]
    tools/kaggle/queue_guard.sh <cpu|t4|rtx> OUTDIR/<job> ACC1 ACC2 ...   (push + queue rule: RTX 30 / T4 15 / CPU 10 min, 3 tries per account)
    job keys: accelerator=cpu|t4|rtx, machine_shape (rtx), competition_sources, kernel_sources, internet

Merged from two generators that ran ~30 kernels in QuantizeMath:
  * research/minimax-rotation-feedback  experiments/kaggle/make_kernels.py   (mode "script": one self-contained
    pipeline file with a JOB placeholder, embedded as json.loads(repr(json.dumps(job))) -- a plain json.dumps
    pasted into Python raised NameError: name 'null');
  * research/cassq-v1  research/cassq/kaggle/make_cassq_kernels.py           (mode "cmds": base64 tarball of code +
    small data, pinned pip packages, a list of shell commands run `par` at a time, each with cpu_count // par threads,
    per-command stdout, progress.log with exit codes, code tree deleted at the end so the output downloads fast).

The jobs file is a Python file that defines JOBS = {name: job}. A job is either
  dict(mode="script", script="path/to/pipeline.py", job={...}, gpu=True)
      the script must contain the line  JOB = None  # replaced by make_kernels.py
  dict(mode="cmds", cmds=["python scripts/x.py ...", ...], par=1, gpu=False,
       include=["mypkg", "scripts"], data=["wt2_test.parquet"], pip=["transformers==5.27.1"],
       env={"OMP_NUM_THREADS": "1"})
      `include` paths are relative to the repo root; `data` files are read from $QQ_DATA (required if data is used)
      and land in data/ inside the kernel; the kernel exports QQ_DATA=<that dir>, QQ_THREADS and OUT=/kaggle/working/out.

Rules learned the hard way (docs/kaggle-compute-guide.md): one long kernel per account; queued > 10 min -> delete and
push again; keep kernel folders (they contain the account name) out of git; each job writes results incrementally.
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
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", *PIP], check=False)
W = "/kaggle/working/code"; os.makedirs(W, exist_ok=True)
tarfile.open(fileobj=io.BytesIO(base64.b64decode(TAR))).extractall(W)
env = dict(os.environ, QQ_DATA=W + "/data", OUT=OUT, PYTHONUNBUFFERED="1",
           QQ_THREADS=str(max(1, (os.cpu_count() or 4) // PAR)), **ENV)
running, todo = {}, list(enumerate(CMDS))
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
            fo.close(); del running[i]
            log(f"[{i+1}/{len(CMDS)}] exit {pr.returncode} after {time.time()-t0:.0f}s")
import shutil; shutil.rmtree(W, ignore_errors=True)   # keep only out/ + progress.log in the kernel output
log("ALL DONE")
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


def build(name, job, user):
    mode = job.get("mode", "cmds")
    fn = name.replace("-", "_") + ".py"
    if mode == "script":
        src = open(os.path.join(ROOT, job["script"])).read()
        code = src.replace(PLACEHOLDER, "JOB = json.loads(" + repr(json.dumps(job["job"])) + ")")
        if code == src:
            raise SystemExit(f"{job['script']} lacks the line: {PLACEHOLDER}")
        if "import json" not in code:
            code = "import json\n" + code
        n = len(job["job"].get("runs", [])) or 1
    elif mode == "cmds":
        tar = tarball(job.get("include", []), job.get("data", []))
        code = (f"TAR = {tar!r}\nCMDS = {json.dumps(job['cmds'])}\nPAR = {int(job.get('par', 1))}\n"
                f"PIP = {json.dumps(job.get('pip', []))}\nENV = {json.dumps(job.get('env', {}))}\n" + RUNNER)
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
    for name in a.names or list(jobs):
        job = jobs[name]
        fn, code, n = build(name, job, a.user)
        d = os.path.join(a.outdir, name)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, fn), "w").write(code)
        acc = job.get("accelerator", "t4" if job.get("gpu") else "cpu")  # cpu | t4 (T4 x2) | rtx (RTX PRO 6000)
        assert acc in ("cpu", "t4", "rtx"), acc
        shape = {"cpu": "", "t4": "NvidiaTeslaT4"}.get(acc) or job.get("machine_shape") or os.environ.get("RTX_MACHINE_SHAPE", "")
        if acc == "rtx" and not shape:
            sys.exit(f"{name}: rtx needs machine_shape (job key or RTX_MACHINE_SHAPE); read it once with "
                     "'kaggle kernels pull <kernel-that-ran-on-RTX> -m' (docs/resource-allocation.md §4)")
        if acc == "rtx" and not job.get("competition_sources"):
            sys.exit(f"{name}: rtx (competition grant) needs competition_sources=[<slug>] (ask the user)")
        meta = dict(id=f"{a.user}/{name}", title=name, code_file=fn, language="python", kernel_type="script",
                    is_private=True, enable_gpu=acc != "cpu", enable_tpu=False,
                    # RTX grant kernels run offline: weights/data come from an asset kernel via kernel_sources
                    enable_internet=bool(job.get("internet", acc != "rtx")),
                    dataset_sources=job.get("dataset_sources", []), kernel_sources=job.get("kernel_sources", []),
                    competition_sources=job.get("competition_sources", []), model_sources=job.get("model_sources", []))
        if shape:
            meta["machine_shape"] = shape
        json.dump(meta, open(os.path.join(d, "kernel-metadata.json"), "w"), indent=1)
        print(f"{d}: {n} {'runs' if job.get('mode') == 'script' else 'commands'} [{acc}]"
              f" -> tools/kaggle/queue_guard.sh {acc} {d} ACC1 ACC2 ...")


if __name__ == "__main__":
    main()
