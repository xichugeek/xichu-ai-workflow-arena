"""Run both acceptance suites against a supplied checkout or bundled example."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent


def check(candidate):
    expected = {"baseline": ROOT / "starter/ledger.py", "reference": ROOT / "reference/ledger.py"}
    source = expected[candidate] if candidate in expected else Path(candidate).resolve(strict=True)
    with tempfile.TemporaryDirectory(prefix="settlement_check_") as tmp:
        work = Path(tmp)
        for origin, name in (
            (source, "ledger.py"),
            (ROOT / "starter/test_visible.py", "test_visible.py"),
            (ROOT / "test_hidden.py", "test_hidden.py"),
        ):
            shutil.copyfile(origin, work / name)
        failed = False
        for label, module in (("PUBLIC", "test_visible"), ("HIDDEN", "test_hidden")):
            cmd = [sys.executable, "-B", "-m", "unittest", "-v", module]
            result = subprocess.run(cmd, cwd=work, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, text=True, timeout=20)
            print(result.stdout.rstrip(), flush=True)
            total = len(re.findall(r"\.\.\. (?:ok|FAIL|ERROR)$", result.stdout, re.M))
            passed = len(re.findall(r"\.\.\. ok$", result.stdout, re.M))
            print(f"{label} {passed}/{total}", flush=True)
            failed |= bool(result.returncode)
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", help="baseline, reference, or path to ledger.py")
    raise SystemExit(check(parser.parse_args().candidate))
