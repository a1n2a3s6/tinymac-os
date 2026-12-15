# KDE application-menu integration

This XDG desktop entry exposes the real `tinymac-dev list` command through Konsole. It does not replace the Plasma launcher, install a shell extension, or claim to be a complete graphical environment manager.

Install for the current user:

```sh
bash packages/desktop/developer-setup/install-user.sh
```

The script creates a Python virtual environment under the user's XDG data directory, installs the local package without dependencies, links the command under `~/.local/bin`, and copies the desktop entry into the user's XDG applications directory. It does not use sudo or modify system files. The desktop session must resolve `tinymac-dev` in its PATH, and Konsole must be installed.
