# HexHPC Node Verification — `ant59` (Job 7512, Q1)

## 1. Verified Hardware & Driver Snapshot
* **Node:** `ant59` (`dl-gpu-a5000`, Slurm job `7512`)
* **GPU:** NVIDIA RTX A5000, 24,564 MiB VRAM, driver `620.70.10`
* **CPU:** Intel Xeon W-1390P @ 3.50GHz (16 logical CPUs, 1 NUMA node)
* **Memory:** 125 GiB RAM (117 GiB available at capture), 0 B swap
* **Container Runtime:** Apptainer `1.5.5-1.el10_3`
* **Python:** `/usr/bin/python3`
* **Block Storage Tooling:** `fio` not installed; `/etc/cufile.json` not present (GDS not configured)

## 2. Storage & Mount Topology (Critical Q1 Finding)
* **Local NVMe Device:** `nvme0n1` (`PM9A1 NVMe Samsung 2048GB`, 1.9T) with partitions `nvme0n1p1` (200M), `nvme0n1p2` (16M), `nvme0n1p3` (476.1G), `nvme0n1p4` (643M), and `nvme0n1p5` (476.9G) — **none mounted**
* **Root Filesystem:** `tmpfs` (10G total, 4.6G avail)
* **Shared Memory:** `tmpfs` on `/dev/shm` (63G total, 63G avail)
* **Network Filesystems:** `/opt` (`warewulf:/opt`, `nfs4`, 655G) and `/home` (`10.60.24.7:/export/home`, `nfs4`, 17T)

## 3. Impact on Q1 Cost Model & Next Steps
* **Blocker / Impediment:** Q1 requires local NVMe cold reads (with GDS/NVMe-oF optional if granted), but `nvme0n1` on `ant59` is currently unmounted under the diskless Warewulf 4 image.
* **Action Required:** Confirm with cluster administrators/supervisor whether a local NVMe scratch directory or device access can be exposed on `ant50–67`.
* **Interim Work:** Proceed with harness scaffolding, model $\beta$ verification, and pinned container/engine checks on `/home` and `/dev/shm` (clearly labeled as non-NVMe staging, not Q1 NVMe fit data).
