#!/usr/bin/env bash
# Reproducible CLI startup measurement; results are environment-specific.
set -euo pipefail
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PYTHONPATH="${repo_root}/packages/developer/tinymac-dev/src${PYTHONPATH:+:${PYTHONPATH}}"
python_bin="${PYTHON:-python3}"
iterations="${1:-10}"
[[ "${iterations}" =~ ^[1-9][0-9]*$ ]] || { echo "iterations must be a positive integer" >&2; exit 2; }
for ((i=1; i<=iterations; i++)); do
  /usr/bin/time -f "run=${i} elapsed_seconds=%e max_rss_kib=%M" \
    "${python_bin}" -m tinymac_dev --help >/dev/null
done
