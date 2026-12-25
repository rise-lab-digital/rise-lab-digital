"""Run the original fictional ID fixtures against the adjacent free CLI.

Only the bundled cases.jsonl and trusted check_ids.py are intended inputs.
No external network, package install, user files, or purchase operations.
"""
import collections
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
EXIT = {"MATCH": 0, "REVIEW": 1, "INVALID_INPUT": 2}


def run():
    cases_path = ROOT / "cases.jsonl"
    if cases_path.stat().st_size > 64 * 1024:
        raise ValueError("fixture file too large")
    rows = [json.loads(line) for line in cases_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not 1 <= len(rows) <= 50 or len({r["id"] for r in rows}) != len(rows):
        raise ValueError("invalid fixture count or duplicate fixture ID")
    counts = collections.Counter()
    details = []
    with tempfile.TemporaryDirectory(prefix="rise-id-eval-") as temp:
        source = pathlib.Path(temp) / "before.csv"
        candidate = pathlib.Path(temp) / "after.json"
        for row in rows:
            source.write_text(row["csv_text"], encoding="utf-8")
            candidate.write_text(row["candidate_json"], encoding="utf-8")
            try:
                p = subprocess.run(
                    [sys.executable, str(ROOT / "check_ids.py"),
                     "--csv", str(source), "--json", str(candidate),
                     "--csv-column", row["csv_column"], "--json-field", row["json_field"]],
                    capture_output=True, text=True, encoding="utf-8",
                    timeout=5, check=False,
                )
                result = json.loads(p.stdout)
                status = result["status"]
                codes = sorted({i["code"] for i in result["issues"]})
                passed = (
                    status == row["expected_status"]
                    and codes == sorted(set(row["expected_issue_codes"]))
                    and p.returncode == EXIT.get(status)
                    and result.get("approval_granted") is False
                    and result.get("version") == "1.0.0"
                )
                detail = {"id": row["id"], "passed": passed,
                          "status": status, "issue_codes": codes, "exit_code": p.returncode}
            except (OSError, ValueError, TypeError, KeyError, subprocess.TimeoutExpired):
                detail = {"id": row["id"], "passed": False, "status": "UNVERIFIED"}
            counts["passed" if detail["passed"] else "failed"] += 1
            details.append(detail)
    report = {"version": "1.0.0", "fixture_count": len(rows),
              "passed": counts["passed"], "failed": counts["failed"],
              "approval_granted": False, "details": details}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if counts["failed"] == 0 else 1


if __name__ == "__main__":
    try:
        raise SystemExit(run())
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"status": "INVALID_FIXTURES", "approval_granted": False}))
        raise SystemExit(2)
