#!/usr/bin/env python3
"""Week 5 Q1 Exact-Restore Measurement Harness."""

import argparse
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path


def write_chunks(chunk_dir: Path, k: int, chunk_bytes: int) -> None:
    chunk_dir.mkdir(parents=True, exist_ok=True)
    payload = b"\x00" * chunk_bytes
    for i in range(k):
        (chunk_dir / f"chunk_{i:05d}.bin").write_bytes(payload)


def read_chunks_timed(chunk_dir: Path, k: int) -> tuple[float, int]:
    t0 = time.perf_counter()
    total_read = 0
    for i in range(k):
        data = (chunk_dir / f"chunk_{i:05d}.bin").read_bytes()
        total_read += len(data)
    t1 = time.perf_counter()
    return (t1 - t0) * 1000.0, total_read


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/q1_grid.json")
    parser.add_argument("--work-dir", default="/dev/shm/q1_harness_tmp")
    parser.add_argument("--storage-backend", default="tmpfs_dev_shm",
                        choices=["tmpfs_dev_shm", "nfsv4_home", "local_nvme"])
    parser.add_argument("--out", default="results/week05_harness/smoke_test.jsonl")
    parser.add_argument("--n-filter", type=int, nargs="*", default=[1024, 4096],
                        help="Subset of token lengths n to run (default: smoke test)")
    parser.add_argument("--repeats", type=int, default=3)
    args = parser.parse_args()

    cfg = json.loads(Path(args.config).read_text())
    is_nvme_fit_eligible = args.storage_backend == "local_nvme"
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    work_root = Path(args.work_dir)
    work_root.mkdir(parents=True, exist_ok=True)

    run_count = 0
    with out_path.open("w") as f:
        for model in cfg["models"]:
            beta = model["beta_bytes_per_token"]
            for n in cfg["token_lengths_n"]:
                if args.n_filter and n not in args.n_filter:
                    continue
                for chunk_tok in cfg["chunk_sizes_tokens"]:
                    k = n // chunk_tok
                    chunk_bytes = chunk_tok * beta
                    chunk_dir = work_root / f"{model['role']}_n{n}_c{chunk_tok}"
                    write_chunks(chunk_dir, k, chunk_bytes)

                    for rep in range(1, args.repeats + 1):
                        elapsed_ms, bytes_total = read_chunks_timed(chunk_dir, k)
                        record = {
                            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                            "model": model["name"],
                            "role": model["role"],
                            "n": n,
                            "chunk_size": chunk_tok,
                            "k": k,
                            "bytes_total": bytes_total,
                            "repeat": rep,
                            "storage_backend": args.storage_backend,
                            "is_nvme_fit_eligible": is_nvme_fit_eligible,
                            "elapsed_ms": round(elapsed_ms, 4),
                            "effective_mib_s": round(
                                (bytes_total / (1024 ** 2)) / (elapsed_ms / 1000.0), 2
                            ) if elapsed_ms > 0 else 0.0,
                        }
                        f.write(json.dumps(record) + "\n")
                        run_count += 1

                    # Clean up chunk files immediately to keep /dev/shm tidy
                    for p in chunk_dir.iterdir():
                        p.unlink()
                    chunk_dir.rmdir()

    if work_root.exists() and not any(work_root.iterdir()):
        work_root.rmdir()

    print(f"Done: wrote {run_count} records to {out_path} (nvme_eligible={is_nvme_fit_eligible})")


if __name__ == "__main__":
    main()
