#!/bin/bash
# Run on the SPUR login host after transferring this directory.
set -euo pipefail
BENCH_DIR=${BENCH_DIR:-/home/shijyang/amd-kernel-debug-bench}
mkdir -p "${BENCH_DIR}/results"
sbatch --parsable --partition=amd-spur --account=amd-burst \
  --nodes=1 --ntasks=1 --cpus-per-task=8 --gpus=1 --mem=32G \
  --time=00:30:00 --job-name=amd-kernel-bench \
  --exclude=crsuse2-m2m-034,crsuse2-m2m-078,crsuse2-m2m-089,crsuse2-m2m-200,crsuse2-m2m-341,crsuse2-m2m-252 \
  --output="${BENCH_DIR}/results/slurm-%j.out" \
  --error="${BENCH_DIR}/results/slurm-%j.err" \
  "${BENCH_DIR}/run_gpu.sh"
