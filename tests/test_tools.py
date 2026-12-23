"""Offline regression tests for tools/. Standard library only; the `kaggle` command is a local stub.

    python -m unittest discover -s tests
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FAKE_TOKEN = "KGAT_" + "x" * 32   # synthetic


class Case(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="reguide-"))
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)

    def run_cmd(self, *cmd, cwd=None, **env):
        return subprocess.run([str(c) for c in cmd], cwd=cwd or self.dir, capture_output=True, text=True, encoding="utf-8",
                              timeout=60, env={**os.environ, **{k: str(v) for k, v in env.items()}})

    def write(self, rel, text):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p


class SecretScan(Case):
    def setUp(self):
        super().setUp()
        self.run_cmd("git", "init", "-q")

    def scan(self, **env):
        return self.run_cmd("bash", ROOT / "tools/audit/secret_scan.sh", **env)

    def test_clean_repo_and_regex_text_pass(self):
        self.write("docs/rules.md", "grep `KGAT_|hf_[A-Za-z0-9]{20,}` before commit\np-task-quantization-experiment-01 "
                                    "mask-rcnn-resnet50-fpn-coco task-mixtral_8x7b_quantized_eval\n")
        r = self.scan()
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_paths_with_spaces_or_vietnamese_names_are_scanned(self):
        for name in ("my notes.md", "ghi chú.md", "docs/working-rules.md"):
            p = self.write(name, FAKE_TOKEN)
            self.assertEqual(self.scan().returncode, 1, name)
            p.unlink()

    def test_token_only_in_the_index_is_found(self):
        p = self.write("a.txt", FAKE_TOKEN)
        self.run_cmd("git", "add", "a.txt")
        p.write_text("removed after staging\n", encoding="utf-8")
        self.assertEqual(self.scan().returncode, 1)

    def test_other_token_families_and_account_names(self):
        for text in ("ghp_" + "a" * 36, "github_pat_" + "a" * 40, "hf_" + "a" * 30, "sk-ant-" + "a" * 30,
                     "x\\nsk-" + "a1-" * 9, "k%3Dghp_" + "a" * 36):
            p = self.write("t.txt", text)
            self.assertEqual(self.scan().returncode, 1, text[:6])
            p.unlink()
        self.write("log.txt", "owner some-account here")
        self.assertEqual(self.scan(QQ_ACCOUNT_NAMES="some-account").returncode, 1)
        self.assertEqual(self.scan(QQ_ACCOUNT_NAMES="other").returncode, 0)

    def test_binary_looking_files_file_names_and_letter_case_are_scanned(self):
        p = self.write("run.log", "")
        p.write_bytes(b"start\0\n" + FAKE_TOKEN.encode() + b"\n")
        self.assertEqual(self.scan().returncode, 1, "file with a NUL byte")
        p.unlink()
        self.write(".gitattributes", "*.dat binary\n")
        p = self.write("x.dat", FAKE_TOKEN)
        self.assertEqual(self.scan().returncode, 1, "file marked binary")
        p.unlink()
        p = self.write("docs/some-account kết quả.json", "{}")
        self.assertEqual(self.scan(QQ_ACCOUNT_NAMES="some-account").returncode, 1, "file name")
        self.assertEqual(self.scan(QQ_ACCOUNT_NAMES="other").returncode, 0)
        p.unlink()
        self.write("log.txt", "owner Some-Account here")
        self.assertEqual(self.scan(QQ_ACCOUNT_NAMES="some-account").returncode, 1, "letter case")

    def test_outside_a_repository_is_not_clean(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_cmd("bash", ROOT / "tools/audit/secret_scan.sh", cwd=d)
            self.assertNotEqual(r.returncode, 0)


class VerifyClaims(Case):
    def claims(self, claims, rows):
        """Install the template where CLAUDE.md says to copy it, then run it."""
        self.write(".git/HEAD", "ref: refs/heads/main\n")
        if rows is not None:
            self.write("results/a/r.jsonl", "".join(json.dumps(r) + "\n" for r in rows))
        src = (ROOT / "tools/audit/verify_claims_template.py").read_text(encoding="utf-8")
        head, tail = src.split("CLAIMS = [\n", 1)
        p = self.write("experiments/verify_claims.py", head + "CLAIMS = [\n" + claims + "\n" + tail)
        return self.run_cmd(sys.executable, p)

    ROWS = [dict(model="m", seed=s, method=k, ppl=v) for s, k, v in ((0, "new", 1.0), (0, "base", 2.0), (1, "new", 3.0), (1, "base", 2.0))]

    def test_copy_in_experiments_reads_the_repository_results(self):
        r = self.claims('("d", "x", 1.0, 0, lambda: pick("a/r.jsonl", "ppl", method="new", seed=0)),'
                        '("d", "w", "1/2", 0, lambda: count_wins("a/r.jsonl", "ppl", "new", "base")),', self.ROWS)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("2/2 claims OK; 1 raw jsonl", r.stdout)

    def test_an_audit_without_claims_is_not_a_pass(self):
        r = self.claims("", self.ROWS)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("NOT RUN", r.stdout)

    def test_missing_file_is_not_a_zero_of_zero_match(self):
        r = self.claims('("d", "w", "0/0", 0, lambda: count_wins("a/none.jsonl", "ppl", "new", "base")),', self.ROWS)
        self.assertEqual(r.returncode, 1)
        self.assertIn("MISSING", r.stdout)

    def test_conflicting_duplicate_rows_and_exceptions_fail_without_hiding_other_claims(self):
        r = self.claims('("d", "w", "1/2", 0, lambda: count_wins("a/r.jsonl", "ppl", "new", "base")),'
                        '("d", "x", 3.0, 0, lambda: pick("a/r.jsonl", "ppl", method="new", seed=1)),',
                        self.ROWS + [dict(self.ROWS[0], ppl=9.0)])
        self.assertEqual(r.returncode, 1)
        self.assertIn("ERROR", r.stdout)
        self.assertIn("1/2 claims OK", r.stdout)

    def test_nonfinite_pairs_and_numeric_claims_are_not_valid_evidence(self):
        r = self.claims('("d", "infinite pair", "0/1", 0, lambda: count_wins("a/r.jsonl", "ppl", "new", "base")),'
                        '("d", "infinite quote", float("inf"), .001, lambda: 1.0),'
                        '("d", "infinite tolerance", 1.0, float("inf"), lambda: 2.0),',
                        [dict(self.ROWS[0], ppl=float("inf")), self.ROWS[1]])
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("0/3 claims OK", r.stdout)

    def test_comparison_errors_do_not_hide_later_claims(self):
        r = self.claims('("d", "wrong type", 2.0, 0, lambda: "bad"),'
                        '("d", "later valid claim", 1.0, 0, lambda: 1.0),', self.ROWS)
        self.assertEqual(r.returncode, 1)
        self.assertIn("ERROR", r.stdout)
        self.assertIn("later valid claim", r.stdout)
        self.assertIn("1/2 claims OK", r.stdout)

    def test_finite_operands_cannot_pass_via_derived_infinity(self):
        r = self.claims('("d", "overflowing difference", sys.float_info.max, 1.5, lambda: -sys.float_info.max),'
                        '("d", "valid boundary", sys.float_info.max, 2.0, lambda: -sys.float_info.max),'
                        '("d", "exact large value", sys.float_info.max, 0, lambda: sys.float_info.max),', self.ROWS)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("MISMATCH d | overflowing difference", r.stdout)
        self.assertIn("2/3 claims OK", r.stdout)

    def test_empty_or_unpaired_file_is_missing_evidence(self):
        for rows in ([], [self.ROWS[0]]):
            with self.subTest(rows=rows):
                r = self.claims('("d", "empty pair", "0/0", 0, lambda: count_wins("a/r.jsonl", "ppl", "new", "base")),', rows)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn("MISSING", r.stdout)


class IdeasCheck(Case):
    GOOD = "# x\n" + "".join(f"\n## {h}\ntext\n" for h in
                             ("Trực giác", "Công thức", "Bằng chứng", "Thực thi", "Điều kiện quyết định", "Bàn giao")) + "\n> prompt\n"

    def check(self, idea, extra=None):
        self.write("tools/ideas_check.py", (ROOT / "tools/ideas_check.py").read_text(encoding="utf-8"))
        self.write("ideas/README.md", "[a](01-a/README.md)\n")
        self.write("ideas/01-a/README.md", idea)
        if extra:
            self.write("doc.md", extra)
        # A legacy locale stands in for Windows, where the default encoding is not UTF-8.
        return self.run_cmd(sys.executable, "-X", "utf8=0", "tools/ideas_check.py", LC_ALL="C", PYTHONCOERCECLOCALE="0",
                            PYTHONIOENCODING="utf-8")

    def test_valid_notebook_passes_under_a_non_utf8_locale(self):
        r = self.check(self.GOOD)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_a_missing_heading_does_not_hide_a_later_misplaced_one(self):
        moved = "# x\n\n## Bằng chứng\nt\n" + self.GOOD[3:].replace("\n## Công thức\ntext\n", "").replace("\n## Bằng chứng\ntext\n", "")
        r = self.check(moved)
        self.assertIn("heading Công thức", r.stderr)
        self.assertIn("heading Bằng chứng", r.stderr)

    def test_link_titles_and_encoded_paths_resolve_but_broken_links_fail(self):
        self.write("a b.md", "x")
        self.assertEqual(self.check(self.GOOD, '[t](a%20b.md "title") [u](<a b.md>)\n').returncode, 0)
        self.assertEqual(self.check(self.GOOD, "[t](missing.md)\n").returncode, 1)


    def test_reference_links_are_checked_and_code_is_not(self):
        self.write("a_(b).md", "x")
        self.assertEqual(self.check(self.GOOD, "[q](a_(b).md) `[t](missing.md)`\n\n```\n[t](missing.md)\n```\n\n[^1]: footnote\n[note]: plain text\n").returncode, 0)
        self.assertEqual(self.check(self.GOOD, "```a``` [t](missing.md)\n\n```\ncode\n```\n").returncode, 1)
        r = self.check(self.GOOD, "[r][z]\n\n[z]: missing.md\n")
        self.assertEqual(r.returncode, 1)
        self.assertIn("missing.md", r.stderr)

    def test_templates_can_be_copied_into_a_project_without_broken_links(self):
        for name in ("IDEA", "FREEZE", "PORTFOLIO", "REVIEW"):
            text = (ROOT / f"templates/{name}_TEMPLATE.md").read_text(encoding="utf-8")
            result = self.check(self.GOOD, text)
            self.assertEqual(result.returncode, 0, f"{name}: {result.stderr}")

    def test_angle_reference_paths_and_multiline_code_spans(self):
        self.write("a b.md", "x")
        text = "`example\n[not a link](missing.md)\n`\n\n[result][r]\n\n[r]: <a b.md> \"title\"\n"
        result = self.check(self.GOOD, text)
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.check(self.GOOD, "[result][r]\n\n[r]: <missing result.md>\n")
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("missing result.md", result.stderr)

    def test_code_span_does_not_hide_links_in_another_paragraph(self):
        text = "`unmatched\n\n[real link](missing.md)\n\n`unmatched\n"
        result = self.check(self.GOOD, text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("missing.md", result.stderr)

    def test_code_spans_require_matching_complete_backtick_runs(self):
        result = self.check(self.GOOD, "``unmatched\n[real link](missing.md)\n`\n")
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("missing.md", result.stderr)
        for text in ("`[example](missing.md)`\n", "`example\n[example](missing.md)\n`\n",
                     "``example `\n[example](missing.md)\n``\n"):
            with self.subTest(text=text):
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_code_spans_stop_at_list_item_boundaries(self):
        for text in (
            "- first stray `\n- [real link](missing.md) `\n",
            "1. first stray `\n2. [real link](missing.md) `\n",
            "- parent\n  - first stray `\n  - [real link](missing.md) `\n",
            "1. parent\n   - first stray `\n2. [real link](missing.md) `\n",
            # Another list type starts a new list, even when its marker is empty or not 1.
            "- first stray `\n+\n  [real link](missing.md) `\n",
            "- first `\nlazy\n2. [real link](missing.md) `\n",
            "1. first stray `\n2) [real link](missing.md) `\n",
            "- parent\n  - first stray `\n  +\n    [real link](missing.md) `\n",
            # The next marker may be indented less than the previous one.
            "   1. first stray `\n2. [real link](missing.md) `\n",
            " * first stray `\n2. [real link](missing.md) `\n",
            "- parent\n    - first stray `\n   +\n     [real link](missing.md) `\n",
            # Spaces after an empty marker do not widen its item.
            "+   \n   first `\n2.   [real link](missing.md) `\n",
        ):
            with self.subTest(broken=text):
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("missing.md", result.stderr)
        for text in (
            "- `example\n  [example](missing.md)\n  `\n",
            "`example\n2. [example](missing.md)\n`\n",
            "- `example\n  2. [example](missing.md)\n  `\n",
            "2. `example\n   [example](missing.md)\n   `\n",
            "`example\n+\n  [example](missing.md) `\n",
            "- `example\n  +\n  [example](missing.md) `\n",
            "- `example\n[example](missing.md)\n`\n",
            "- `example\n      2. [example](missing.md)\n  `\n",
            "*\n`example\n2. [example](missing.md) `\n",
        ):
            with self.subTest(code=text):
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_code_spans_reset_after_list_block_boundaries(self):
        for block in ("# Heading", "***", "---", "<!-- comment -->"):
            with self.subTest(block=block, outside=True):
                text = "- item\n" + block + "\n`example\n2. [example](missing.md) `\n"
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 0, result.stderr)
            with self.subTest(block=block, outside=False):
                text = "- item\n  " + block + "\n  `example\n2. [real link](missing.md) `\n"
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("missing.md", result.stderr)

    def test_code_spans_close_empty_items_after_blank_lines(self):
        for marker in ("+", "1."):
            with self.subTest(empty=marker):
                text = marker + "\n\n" + " " * (len(marker) + 1) + "`example\n2. [example](missing.md) `\n"
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 0, result.stderr)
        for text in (
            "+\n  `example\n2. [real link](missing.md) `\n",
            "+ item\n\n  `example\n2. [real link](missing.md) `\n",
            "- parent\n  +\n\n    `example\n2. [real link](missing.md) `\n",
        ):
            with self.subTest(retained_parent=text):
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("missing.md", result.stderr)

    def test_code_spans_track_nested_markers_on_one_line(self):
        for text in (
            "  1.\n3)   lazy\n3) 2. text `\n   2.   [real link](missing.md) `\n",
            "3) 2. text `\n   2. [real link](missing.md) `\n",
            "- - `example\n  2. [real link](missing.md) `\n",
        ):
            with self.subTest(broken=text):
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("missing.md", result.stderr)
        for text in (
            "- - `example\n    2. [example](missing.md)\n    `\n",
            "text `\n2. - [example](missing.md) `\n",
        ):
            with self.subTest(code=text):
                result = self.check(self.GOOD, text)
                self.assertEqual(result.returncode, 0, result.stderr)


class KaggleWatchers(Case):
    def setUp(self):
        super().setUp()
        stub = self.write("bin/kaggle", '#!/bin/bash\n[ "$2" = status ] || { echo "[log] line"; exit 0; }\n'
                          's=$(cat "$STATES/${3##*/}" 2>/dev/null)\n'
                          '[ -n "$s" ] || { echo "connection error" >&2; exit 1; }\n'
                          'echo "$3 has status \\"KernelWorkerStatus.$s\\""\n')
        stub.chmod(0o755)
        self.write("bin/sleep", "#!/bin/bash\nexit 0\n").chmod(0o755)
        self.write("home/.kaggle/access_token", "another account")
        self.write("home/.kaggle_u/access_token", "stub")
        self.env = dict(PATH=f"{self.dir}/bin:{os.environ['PATH']}", HOME=self.dir / "home", STATES=self.dir / "s",
                        KAGGLE_TOKEN_DIR=self.dir / "home")

    def state(self, **kernels):
        for k, v in kernels.items():
            self.write(f"s/{k}", v)

    def tool(self, name, *a):
        return self.run_cmd("bash", ROOT / "tools/kaggle" / name, *a, **self.env)

    def progress(self, *kernels):
        return self.tool("progress.sh", int(datetime.now().timestamp()) - 600, 100, *kernels).stdout

    def test_progress_is_complete_only_when_every_kernel_is_terminal(self):
        self.state(a="COMPLETE", b="ERROR", c="CANCEL_REQUESTED")
        self.assertIn("100%", self.progress("u/a", "u/b"))
        self.assertIn(" 10%", self.progress("u/a", "u/c"))
        unreachable = self.progress("u/a", "u/unreachable")
        self.assertIn(" 10%", unreachable)
        self.assertIn("unreachable:UNKNOWN", unreachable)

    def test_a_missing_account_token_never_falls_back_to_another_identity(self):
        self.state(a="COMPLETE")
        self.assertIn("UNKNOWN", self.tool("watch.sh", "other", "a", 1).stdout)
        self.assertIn("a:UNKNOWN", self.progress("other/a"))

    def test_progress_rejects_missing_arguments(self):
        self.assertNotEqual(self.tool("progress.sh", 0, 0, "u/a").returncode, 0)
        self.assertNotEqual(self.tool("progress.sh", 0, 10).returncode, 0)

    def test_wait_done_ignores_unreadable_states(self):
        self.state(a="RUNNING", b="COMPLETE")
        self.assertIn("u/b COMPLETE", self.tool("wait_done.sh", 1, "u/a", "u/unreachable", "u/b").stdout)
        r = self.tool("wait_done.sh", 0, "u/a", "u/unreachable")
        self.assertIn("still waiting", r.stdout)

    def test_watch_reports_an_unreadable_state_instead_of_a_stop(self):
        self.assertIn("UNKNOWN", self.tool("watch.sh", "u", "unreachable", 1).stdout)
        self.state(a="COMPLETE")
        self.assertIn("u/a COMPLETE", self.tool("watch.sh", "u", "a", 1).stdout)


class Ledger(Case):
    def led(self, *a):
        return self.run_cmd(sys.executable, ROOT / "tools/kaggle/ledger.py", *a, KAGGLE_LEDGER=self.dir / "l.tsv")

    def test_add_enforces_the_slot_limit_even_when_called_concurrently(self):
        with ThreadPoolExecutor(8) as ex:
            rs = list(ex.map(lambda i: self.led("add", "acc", f"k{i}", "cpu", "1"), range(8)))
        self.assertEqual(sum(r.returncode == 0 for r in rs), 3)
        self.assertIn("cpu 3/3", self.led("status").stdout)
        self.assertEqual(self.led("add", "acc", "g1", "t4", "1").returncode, 0)
        self.assertNotEqual(self.led("add", "acc", "g2", "rtx", "1").returncode, 0)

    def test_done_requires_an_account_when_the_kernel_name_is_shared(self):
        self.led("add", "a", "k", "cpu", "1")
        self.led("add", "b", "k", "cpu", "1")
        self.assertNotEqual(self.led("done", "k", "0.5").returncode, 0)
        self.assertEqual(self.led("done", "a/k", "0.5").returncode, 0)
        s = self.led("status").stdout
        self.assertIn("a\tcpu 0/3", s)
        self.assertIn("b\tcpu 1/3", s)

    def test_pick_respects_explicit_candidate_accounts(self):
        self.assertEqual(self.led("add", "old-account", "old-job", "cpu", "1").returncode, 0)
        self.assertEqual(self.led("done", "old-account/old-job", "0.5").returncode, 0)
        self.assertEqual(self.led("add", "chosen-account", "busy", "cpu", "1").returncode, 0)
        r = self.led("pick", "cpu", "1", "chosen-account")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "chosen-account"), r.stderr)

    def test_duplicate_running_kernel_is_refused_without_mutation(self):
        self.assertEqual(self.led("add", "a", "k", "cpu", "1").returncode, 0)
        before = (self.dir / "l.tsv").read_bytes()
        for kind, est in (("cpu", "1"), ("t4", "2")):
            with self.subTest(kind=kind):
                self.assertNotEqual(self.led("add", "a", "k", kind, est).returncode, 0)
                self.assertEqual((self.dir / "l.tsv").read_bytes(), before)
        self.assertEqual(self.led("done", "a/k", "0.5").returncode, 0)

    def test_pick_rejects_invalid_kind_or_hours(self):
        for kind, est in (("bogus", "1"), ("cpu", "-1"), ("cpu", "nan"), ("cpu", "inf"), ("t4", "-99")):
            with self.subTest(kind=kind, hours=est):
                self.assertNotEqual(self.led("pick", kind, est, "a").returncode, 0)

    def test_invalid_hours_are_rejected_before_they_corrupt_the_file(self):
        for h in ("x", "-1", "nan"):
            self.assertNotEqual(self.led("add", "a", "k", "t4", h).returncode, 0, h)
        self.assertEqual(self.led("status").returncode, 0)

    def test_gpu_week_starts_saturday_and_counts_a_kernel_still_running_across_it(self):
        sys.path.insert(0, str(ROOT / "tools/kaggle"))
        self.addCleanup(sys.path.remove, str(ROOT / "tools/kaggle"))
        import ledger
        for day in range(7):
            now = datetime(2026, 12, 19, 5, tzinfo=timezone.utc) + timedelta(days=day)
            self.assertEqual(ledger.week_start(now).isoformat(), "2026-12-19T00:00:00+00:00")
        self.assertEqual(ledger.week_start(datetime(2026, 12, 26, tzinfo=timezone.utc)).day, 26)
        old = (ledger.week_start() - timedelta(hours=2)).isoformat()
        self.write("l.tsv", f"{old}\ta\tk\tt4\t9\trunning\t\n{old}\ta\tj\tt4\t5\tdone\t5\n")
        # The finished kernel ran 2 h before the week started and 3 h inside it.
        self.assertIn("gpu_h_week 12.0", self.led("status").stdout)
        self.write("l.tsv", f"{old}\ta\tj\tt4\t1\tdone\t1\n")
        self.assertIn("gpu_h_week 0.0", self.led("status").stdout)


class MakeKernels(Case):
    def build(self, jobs, *names, **env):
        self.write("jobs.py", f"JOBS = {jobs!r}\n")
        return self.run_cmd(sys.executable, ROOT / "tools/kaggle/make_kernels.py", "--jobs", "jobs.py", "out", "user", *names, **env)

    def meta(self, name):
        return json.loads((self.dir / "out" / name / "kernel-metadata.json").read_text())

    def test_cpu_job_never_inherits_the_rtx_machine_shape(self):
        r = self.build({"cpu-job": dict(cmds=["true"]), "t4-job": dict(cmds=["true"], gpu=True)}, RTX_MACHINE_SHAPE="SomeRtx")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("machine_shape", self.meta("cpu-job"))
        self.assertEqual(self.meta("t4-job")["machine_shape"], "NvidiaTeslaT4")
        self.assertNotIn("queue_guard", r.stdout)

    def test_a_rejected_job_leaves_the_previous_package_untouched(self):
        self.assertEqual(self.build({"j": dict(cmds=["true"], gpu=True)}).returncode, 0)
        before = {p.name: p.read_bytes() for p in (self.dir / "out/j").iterdir()}
        for bad in (dict(accelerator="rtx"), dict(accelerator="tpu"), dict(accelerator="rtx", machine_shape="X")):
            self.assertNotEqual(self.build({"j": dict(cmds=["echo new"], **bad)}).returncode, 0)
            self.assertEqual({p.name: p.read_bytes() for p in (self.dir / "out/j").iterdir()}, before)

    def test_a_string_is_not_split_into_one_character_commands(self):
        for bad in (dict(cmds="python a.py"), dict(cmds=["true"], pip="numpy")):
            self.assertNotEqual(self.build({"j": bad}).returncode, 0)

    def test_invalid_input_preserves_every_previous_package_in_a_batch(self):
        jobs = {"first": dict(cmds=["echo old first"]), "second": dict(cmds=["echo old second"])}
        self.assertEqual(self.build(jobs).returncode, 0)
        folder = self.dir / "out"
        snapshot = lambda: {str(p.relative_to(folder)): p.read_bytes() for p in folder.rglob("*") if p.is_file()}
        before = snapshot()
        for invalid in (dict(dataset_sources={"owner/data"}), dict(cmds=[None]), dict(pip=[None]),
                        dict(include=[None]), dict(data=[None]), dict(kernel_sources=[None]),
                        dict(gpu="false"), dict(internet="false"), dict(env={1: "value"})):
            with self.subTest(invalid=invalid):
                bad = {"first": dict(cmds=["echo new first"]), "second": {"cmds": ["echo new second"], **invalid}}
                result = self.build(bad)
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertEqual(snapshot(), before, result.stderr)

    def test_command_package_and_source_lists_contain_strings(self):
        for key in ("cmds", "pip", "include", "data", "dataset_sources", "competition_sources", "kernel_sources", "model_sources"):
            with self.subTest(key=key):
                job = dict(cmds=["true"])
                job[key] = [None]
                self.assertNotEqual(self.build({"job": job}).returncode, 0)

    def test_generated_runner_executes_non_ascii_commands_and_reports_failures(self):
        r = self.build({"job": dict(cmds=["echo 'xin chào 😀'", "exit 3"], par=2, env={"A": "1"})})
        self.assertEqual(r.returncode, 0, r.stderr)
        code = (self.dir / "out/job/job.py").read_text(encoding="utf-8").replace("/kaggle/working", str(self.dir / "w")).replace("time.sleep(5)", "time.sleep(0.05)")
        (self.dir / "w").mkdir()
        self.write("run.py", code)
        r = self.run_cmd(sys.executable, "run.py")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual((self.dir / "w/out/cmd1.stdout").read_text(encoding="utf-8"), "xin chào 😀\n")
        self.assertIn("ALL DONE: 1 of 2 commands failed", (self.dir / "w/progress.log").read_text())

    def test_script_mode_keeps_future_imports_valid_and_needs_no_json_import(self):
        self.write("p.py", "from __future__ import annotations\nimport jsonlines_like as _x\nJOB = None  # replaced by make_kernels.py\nprint(JOB['a'])\n")
        self.write("jsonlines_like.py", "")
        r = self.build({"s-job": dict(mode="script", script=str(self.dir / "p.py"), job={"a": None})})
        self.assertEqual(r.returncode, 0, r.stderr)
        r = self.run_cmd(sys.executable, self.dir / "out/s-job/s_job.py", PYTHONPATH=self.dir)
        self.assertEqual((r.returncode, r.stdout), (0, "None\n"), r.stderr)

    def test_invalid_parallelism_is_rejected_at_build_time(self):
        for par in (0, -1, 1.5, True):
            with self.subTest(par=par):
                self.assertNotEqual(self.build({"job": dict(cmds=["true"], par=par)}).returncode, 0)

    def test_reserved_environment_keys_fail_at_build_time(self):
        for key in ("OUT", "QQ_DATA", "QQ_THREADS", "PYTHONUNBUFFERED"):
            with self.subTest(key=key):
                r = self.build({"job": dict(cmds=["true"], env={key: "override"})})
                self.assertNotEqual(r.returncode, 0)
                self.assertIn(key, r.stderr)

    def test_failed_pinned_install_stops_before_any_command(self):
        r = self.build({"job": dict(cmds=["echo SHOULD_NOT_RUN"], pip=["fake-pinned-package==1.2.3"])})
        self.assertEqual(r.returncode, 0, r.stderr)
        code = (self.dir / "out/job/job.py").read_text(encoding="utf-8").replace("/kaggle/working", str(self.dir / "w")).replace("time.sleep(5)", "time.sleep(0.01)")
        self.write("run.py", code)
        self.write("wrapper.py", "import runpy, subprocess\n"
                   "def failed_install(args, **kwargs):\n"
                   "    assert args[1:4] == ['-m', 'pip', 'install']\n"
                   "    return subprocess.CompletedProcess(args, 7)\n"
                   "subprocess.run = failed_install\nrunpy.run_path('run.py', run_name='__main__')\n")
        r = self.run_cmd(sys.executable, "wrapper.py")
        self.assertEqual(r.returncode, 7, r.stdout + r.stderr)
        self.assertFalse((self.dir / "w/out/cmd1.stdout").exists())
        self.assertIn("PIP INSTALL FAILED", (self.dir / "w/progress.log").read_text())


if __name__ == "__main__":
    unittest.main()
