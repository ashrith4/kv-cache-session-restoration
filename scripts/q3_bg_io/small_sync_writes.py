#!/usr/bin/env python3
import argparse
import os
import subprocess
import tempfile
import time
from pathlib import Path

PROFILES = {
    "low":    {"sleep_s": 0.20, "append_bytes": 256,  "git_every": 10},
    "medium": {"sleep_s": 0.05, "append_bytes": 1024, "git_every": 5},
    "high":   {"sleep_s": 0.005,"append_bytes": 4096, "git_every": 2},
}


def run_git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main() -> None:
    parser = argparse.ArgumentParser(description="Q3 small synchronous write + git generator")
    parser.add_argument("--target-dir", required=True, help="Directory on target NVMe mount")
    parser.add_argument("--intensity", choices=PROFILES.keys(), default="medium")
    parser.add_argument("--duration", type=float, default=30.0, help="Duration in seconds")
    args = parser.parse_args()

    cfg = PROFILES[args.intensity]
    base = Path(args.target_dir) / "q3_sync_scratch"
    base.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(dir=base, prefix="git_io_") as tmp:
        repo = Path(tmp)
        run_git(repo, "init", "-q")
        run_git(repo, "config", "user.email", "bench@local.invalid")
        run_git(repo, "config", "user.name", "q3-bench")

        log_file = repo / "session.log"
        payload = b"x" * cfg["append_bytes"]
        deadline = time.monotonic() + args.duration
        step = 0

        while time.monotonic() < deadline:
            fd = os.open(log_file, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
            try:
                os.write(fd, payload)
                os.fsync(fd)
            finally:
                os.close(fd)

            step += 1
            if step % cfg["git_every"] == 0:
                (repo / f"note_{step % 16}.txt").write_text(f"step={step}\n", encoding="utf-8")
                run_git(repo, "status")
                run_git(repo, "add", ".")
                run_git(repo, "commit", "-q", "-m", f"tick-{step}")

            if cfg["sleep_s"] > 0:
                time.sleep(cfg["sleep_s"])


if __name__ == "__main__":
    main()
