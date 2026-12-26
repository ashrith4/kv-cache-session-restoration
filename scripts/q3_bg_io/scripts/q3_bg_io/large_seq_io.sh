#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${1:?Usage: $0 <target_dir> <low|medium|high> [duration_sec]}"
INTENSITY="${2:-medium}"
DURATION="${3:-30}"

WORK_FILE="${TARGET_DIR}/q3_seq_fio.bin"
mkdir -p "${TARGET_DIR}"

case "${INTENSITY}" in
  low)
    RATE="250M"
    JOBS=1
    ;;
  medium)
    RATE="1G"
    JOBS=2
    ;;
  high)
    RATE="3G"
    JOBS=4
    ;;
  *)
    echo "Invalid intensity: ${INTENSITY} (use low|medium|high)" >&2
    exit 1
    ;;
esac

fio \
  --name="q3_seq_${INTENSITY}" \
  --filename="${WORK_FILE}" \
  --size=4G \
  --rw=randrw \
  --rwmixwrite=70 \
  --bs=1M \
  --ioengine=libaio \
  --direct=1 \
  --numjobs="${JOBS}" \
  --rate="${RATE}" \
  --time_based \
  --runtime="${DURATION}" \
  --group_reporting
