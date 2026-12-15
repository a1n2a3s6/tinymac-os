# tinymac-dev

A small, dependency-free, user-space CLI for creating and managing isolated Fedora Toolbox environments. It does not install packages on the host, request root, start a daemon, or execute project commands.

## Requirements

- Python 3.10 or newer.
- `toolbox` and `podman` available in the user's `PATH`.
- A working Podman user session configured by the host distribution.

The M0 candidate recipe targets Fedora Kinoite 45, but the current recipe does not explicitly pin a Plasma minor version, display protocol, or display manager. This utility is independent of those desktop choices and is not yet integrated into an OS image.

## Install for the current user

From the repository root:

```sh
bash packages/desktop/developer-setup/install-user.sh
```

The installer creates a private virtual environment and application entry under the user's XDG data directory and a command link under `~/.local/bin`. Ensure that directory is in PATH. No administrator privileges are needed.

## Commands

```sh
tinymac-dev doctor
tinymac-dev create web-api
tinymac-dev create data-tools --image registry.fedoraproject.org/fedora-toolbox:45
tinymac-dev list
tinymac-dev status web-api
tinymac-dev remove web-api
tinymac-dev remove web-api --yes
```

The `create` and `remove` commands call Toolbox using fixed argument arrays (never a shell). Environment names are validated. An optional image is passed directly to Toolbox after conservative syntax validation; users should only select trusted image publishers. Removing a Toolbox environment deletes its container; it does not delete the user's project directory.

## Validation

```sh
PYTHONPATH=packages/developer/tinymac-dev/src python3 -m unittest discover -s tests/developer -v
PYTHONPATH=packages/developer/tinymac-dev/src python3 -m tinymac_dev --help
```

This package currently manages Toolbox lifecycle only. It does not yet create language-specific project files, install runtimes, configure GPU passthrough, or change system settings.
