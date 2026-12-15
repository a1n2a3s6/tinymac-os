#!/usr/bin/env bash
# Install tinymac-dev and its KDE application-menu entry for the current user.
set -euo pipefail
package_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../developer/tinymac-dev" && pwd)"
venv_dir="${XDG_DATA_HOME:-${HOME}/.local/share}/tinymac-dev/venv"
bin_dir="${HOME}/.local/bin"
applications_dir="${XDG_DATA_HOME:-${HOME}/.local/share}/applications"

command -v python3 >/dev/null 2>&1 || { echo "python3 is required" >&2; exit 1; }
python3 -m venv "${venv_dir}"
"${venv_dir}/bin/pip" install --no-deps "${package_dir}"
install -d -m 0755 "${bin_dir}" "${applications_dir}"
ln -sfn "${venv_dir}/bin/tinymac-dev" "${bin_dir}/tinymac-dev"
install -m 0644 "$(dirname "${BASH_SOURCE[0]}")/tinymac-dev.desktop" "${applications_dir}/tinymac-dev.desktop"
printf 'Installed tinymac-dev for this user. Ensure %s is in PATH.\n' "${bin_dir}"
printf 'KDE application entry: %s/tinymac-dev.desktop\n' "${applications_dir}"
