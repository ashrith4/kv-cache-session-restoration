# HexHPC Node Verification — ant59 (Job 7512, Q1)

- Node: `ant59` (`dl-gpu-a5000`, Slurm job `7512`)
- GPU: NVIDIA RTX A5000, 24,564 MiB VRAM, driver `620.70.10`
- CPU: Intel Xeon W-1390P @ 3.50GHz (16 logical CPUs, 1 NUMA node)
- Memory: 125 GiB RAM (117 GiB available at capture), 0 B swap
- Storage finding: `nvme0n1` (`PM9A1 NVMe Samsung 2048GB`, 1.9T, partitions `p1`–`p5`) is unmounted; active mounts are `tmpfs` (`/` 10G, `/dev/shm` 63G) and NFSv4 (`/home`, `/opt`). `/etc/cufile.json` is absent and `fio` is not installed.
