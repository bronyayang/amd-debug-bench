#!/bin/bash
set -euo pipefail
BENCH_DIR=${BENCH_DIR:-$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)}
IMAGE=${IMAGE:-rocm/sgl-dev@sha256:9f3b90754a6598829051b8783f31a60528236798d4a62d3e6e1724ea21b4c1ca}
VISIBLE_GPUS=${ROCR_VISIBLE_DEVICES:-${SPUR_JOB_GPUS:-}}
test -n "${VISIBLE_GPUS}" || { echo "No scheduler-assigned GPU found"; exit 2; }
RUN_ID=${RUN_ID:-gpu-${SLURM_JOB_ID:-${SPUR_JOB_ID:-manual}}}
CORPUS_ROOT=${CORPUS_ROOT:-corpus-expanded}
mkdir -p "${BENCH_DIR}/results/${RUN_ID}"
for attempt in $(seq 1 18); do
  docker info >/dev/null 2>&1 && break
  sleep 5
done
docker image inspect "${IMAGE}" --format '{{.Id}} {{json .RepoDigests}}' > "${BENCH_DIR}/results/${RUN_ID}/image.txt"
sha256sum "${BENCH_DIR}/bench.py" "${BENCH_DIR}/cases.py" "${BENCH_DIR}/expanded_cases.py" "${BENCH_DIR}/case_data.py" "${BENCH_DIR}/bridge.hip.cpp" "${BENCH_DIR}/run_gpu.sh" > "${BENCH_DIR}/results/${RUN_ID}/sources.sha256"
tar -czf "${BENCH_DIR}/results/${RUN_ID}/source-snapshot.tar.gz" -C "${BENCH_DIR}" \
  bench.py cases.py expanded_cases.py case_data.py bridge.hip.cpp run_gpu.sh submit_spur.sh
validation_args=(validate --root "${CORPUS_ROOT}" --run "${RUN_ID}" --repeats "${REPEATS:-3}")
if [ -n "${BENCH_CASES:-}" ]; then validation_args+=(--cases "${BENCH_CASES}"); fi
timeout 25m docker run --rm --pull=never \
  --device=/dev/kfd --device=/dev/dri --group-add video \
  --ipc=host --network=none \
  -e HIP_VISIBLE_DEVICES="${VISIBLE_GPUS}" \
  -e HSA_DISABLE_COREDUMP_ON_EXCEPTION=1 \
  -v "${BENCH_DIR}:/bench" -w /bench \
  "${IMAGE}" python3 -u bench.py "${validation_args[@]}"
