#!/usr/bin/env bash
set -euo pipefail

DEVICE="${1:?Usage: $0 <nvme_device_no_dev_prefix e.g. nvme0n1> <target_dir> <sync|seq> <low|medium|high> [duration_sec]}"
TARGET_DIR="${2:?}"
MODE="${3:?}"
INTENSITY="${4:-medium}"
DURATION="${5:-30}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="${SCRIPT_DIR}/../../results/week02_q3_io"
mkdir -p "${OUT_DIR}"

STAMP="$(date +%Y%m%d_%H%M%S)"
IOSTAT_LOG="${OUT_DIR}/iostat_${MODE}_${INTENSITY}_${STAMP}.log"

iostat -x -d -k 1 > "${IOSTAT_LOG}" &
IOSTAT_PID=$!
trap 'kill "${IOSTAT_PID}" 2>/dev/null || true' EXIT

if [[ "${MODE}" == "sync" ]]; then
  python3 "${SCRIPT_DIR}/small_sync_writes.py" \
    --target-dir "${TARGET_DIR}" \
    --intensity "${INTENSITY}" \
    --duration "${DURATION}"
elif [[ "${MODE}" == "seq" ]]; then
  "${SCRIPT_DIR}/large_seq_io.sh" "${TARGET_DIR}" "${INTENSITY}" "${DURATION}"
else
  echo "Invalid mode: ${MODE} (use sync|seq)" >&2
  exit 1
fi

echo "Saved iostat log to ${IOSTAT_LOG}"
