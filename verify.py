"""Verify the stored experiment offline, or generate fresh local predictions."""

import argparse
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent


def run(*args):
    subprocess.run([sys.executable, "-B", *args], cwd=here, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rerun", type=Path, metavar="DIRECTORY")
    args = parser.parse_args()
    try:
        run("-m", "unittest", "discover")
        run("score.py", "--check")
        if args.rerun:
            import run as runner
            from score import WEIGHTS

            models = {m["name"]: m["digest"].removeprefix("sha256:") for m in runner.api("tags")["models"]}
            for name, digest in WEIGHTS.items():
                if models.get(name) != digest:
                    sys.exit(f"Missing or changed weights for {name}. Expected {digest}.")
            destination = args.rerun.resolve()
            if destination.is_relative_to(here):
                sys.exit("Choose a directory outside the repository for new predictions.")
            destination.mkdir(parents=True, exist_ok=True)
            out = destination / "responses.jsonl"
            run("run.py", str(out))
            run("score.py", "--results", str(out), "--out", str(destination / "report.md"))
            print("Fresh inference finished.", destination)
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Replay stopped. See the step above. {error}")
