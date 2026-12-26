# Week 3: Q3 Telemetry Summary & Contention Prep

## Parsed Week 2 Baselines (`nvme0n1`, `diskstats`)
- `seq_low` (8s): 89.06 MB/s, 360.9 IOPS, ~2.1% util
- `seq_medium` (7s): 219.44 MB/s, 879.9 IOPS, ~4.0% util
- `seq_high` (3s): 1024.03 MB/s, 4101.7 IOPS, ~20.8% util
- `sync_low` (29s): 0.12 MB/s, 20.4 IOPS, ~0.5% util
- `sync_medium` (30s): 0.34 MB/s, 58.0 IOPS, ~1.1% util
- `sync_high` (30s): 1.68 MB/s, 205.1 IOPS, ~2.9% util

## Observations & Next Checks
- All three intensities are monotonic in both classes.
- `seq` durations are short (3–8s); extend loop counts for steady-state contention runs.
- Cold-read isolation: pending verification via direct I/O or KV working set > RAM alongside Q1's early harness.
