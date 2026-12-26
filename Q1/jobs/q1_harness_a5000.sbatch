#!/bin/bash
#SBATCH --job-name=q1_harness_w5
#SBATCH --partition=dl-gpu-a5000
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --hint=nomultithread
#SBATCH --time=00:30:00
#SBATCH --output=results/week05_harness/slurm-%j.out

set -euo pipefail

module load ohpc gnu16/16.2.0 cuda apptainer-hpc/1.5.5
export APPTAINER_CACHEDIR="${HOME}/.apptainer/cache"
export APPTAINER_TMPDIR="/dev/shm/${USER}_apptainer_tmp"
mkdir -p "${APPTAINER_CACHEDIR}" "${APPTAINER_TMPDIR}"

cd "${HOME}/kv-cache-session-restoration"

# Staging smoke test on /dev/shm (NOT eligible for final NVMe cost-model fit)
python3 scripts/run_q1_harness.py \
  --config configs/q1_grid.json \
  --work-dir "/dev/shm/${USER}_q1_${SLURM_JOB_ID}" \
  --storage-backend tmpfs_dev_shm \
  --n-filter 1024 4096 \
  --repeats 3 \
  --out "results/week05_harness/smoke_test_job${SLURM_JOB_ID}.jsonl"
