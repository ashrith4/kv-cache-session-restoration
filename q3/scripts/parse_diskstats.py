#!/usr/bin/env python3
import csv
import glob
import sys
from pathlib import Path

SECTOR_BYTES = 512


def summarize(path: Path) -> None:
    rows = []
    with path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({k: int(v) for k, v in r.items()})
    if len(rows) < 2:
        print(f"{path.name}: not enough samples")
        return

    dt = max(1, rows[-1]["ts_epoch"] - rows[0]["ts_epoch"])
    d_writes = rows[-1]["writes_completed"] - rows[0]["writes_completed"]
    d_sectors = rows[-1]["sectors_written"] - rows[0]["sectors_written"]
    d_io_ms = rows[-1]["time_ms_io"] - rows[0]["time_ms_io"]

    write_mb_s = (d_sectors * SECTOR_BYTES) / (1024 * 1024) / dt
    write_iops = d_writes / dt
    util_pct = min(100.0, (d_io_ms / (dt * 1000.0)) * 100.0)
    print(
        f"{path.name}: dt={dt}s  write_MB_s={write_mb_s:.2f}  "
        f"write_IOPS={write_iops:.1f}  util_est={util_pct:.1f}%"
    )


def main() -> None:
    pattern = sys.argv[1] if len(sys.argv) > 1 else "q3/results/week02_q3_io/diskstats_*.csv"
    files = sorted(Path(p) for p in glob.glob(pattern))
    if not files:
        print(f"No files matched: {pattern}")
        return
    for p in files:
        summarize(p)


if __name__ == "__main__":
    main()
