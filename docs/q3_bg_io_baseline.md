# Week 2: Q3 Background I/O Baselines (`hexhpc`)

- **Host / Device:** `hexhpc` login node (`mi23744`), `nvme0n1` (`PC801 NVMe SK hynix 1TB`, 953.9G, unmounted in `lsblk`; scratch runs used `/tmp/mi23744_q3_bench` on `/`).
- **Tooling Gap:** Neither `iostat` (`sysstat`) nor `fio` was installed in the default environment or modules (only Spack/EasyBuild recipes existed under `/opt/ohpc/pub/...`).
- **Fallbacks Used:**
  - Telemetry: `/tmp/diskstats_logger.sh` polling `/proc/diskstats` into CSV logs under `q3/results/`.
  - Sequential I/O: `dd` with `fdatasync` across `low` (256 MB), `medium` (512 MB), and `high` (1024 MB) paced runs (initial 1 GiB check: ~4.0 GB/s in 0.27 s).
  - Small sync writes: `small_sync_writes.py` (`fsync` appends + `git` operations) across `low`, `medium`, and `high`.
