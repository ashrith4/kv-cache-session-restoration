# Week 3: Pinned Environment & Candidate Models (Q1)

## Environment Snapshot (ant59, Job 7512)
- Node: `ant59` (`dl-gpu-a5000`, NVIDIA RTX A5000, 24564 MiB VRAM, driver `620.70.10`)
- Captured: `Fri Dec 18 10:37:34 UTC 2026`
- Loaded Lmod modules: `ohpc`, `gnu16/16.2.0`, `openmpi5/5.0.11`, `ucx/1.22.0`, `hwloc/2.15.0`, `prun/3`, `autotools`, `cuda`, `apptainer-hpc/1.5.5`, `cmake/4.4.4`
- Toolchain: `gcc 16.2.0`, `cmake 4.4.4`, `apptainer 1.5.5-1.el10_3`, `Python 3.12.16`
- Snapshot log: `results/week03_pins/env_snapshot.txt`

## Engine & Cache Layer Status
- No `vllm`, `lmcache`, or `fio` Lmod modules are present on HexHPC; container/commit pins will be recorded once the Apptainer image is built or pulled.
- Storage note: `nvme0n1` remains unmounted on `ant59`, and `/etc/cufile.json` is absent.

## Candidate Models (KV Bytes per Token)
- Main model (`main_model_A`): `Qwen/Qwen2.5-7B-Instruct` (BF16) — `57344` bytes/token (`56.00 MiB` per 1K tokens)
- Second model (`second_model_B`): `Qwen/Qwen2.5-3B-Instruct` (BF16) — `36864` bytes/token (`36.00 MiB` per 1K tokens)
- JSON artifact: `results/week03_pins/candidate_beta.json`
