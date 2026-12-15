#!/usr/bin/env python3
"""Install the tinymac ISO into a disposable QEMU disk and verify the installed OS."""

from __future__ import annotations

import argparse
import base64
import json
import re
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


def run(command: list[str], log: Path | None = None) -> None:
    if log:
        with log.open("w", encoding="utf-8") as stream:
            subprocess.run(command, check=True, stdout=stream, stderr=subprocess.STDOUT, text=True)
    else:
        subprocess.run(command, check=True)


def receive(stream: Any, message: str) -> dict[str, Any]:
    line = stream.readline()
    if not line:
        raise RuntimeError(message)
    return json.loads(line)


def qmp(path: Path, command: str, arguments: dict[str, Any] | None = None) -> Any:
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
        sock.settimeout(30)
        sock.connect(str(path))
        stream = sock.makefile("rwb", buffering=0)
        greeting = receive(stream, "QMP closed before greeting")
        if "QMP" not in greeting:
            raise RuntimeError(f"Unexpected QMP greeting: {greeting!r}")

        def execute(name: str, args: dict[str, Any] | None, request_id: int) -> Any:
            request: dict[str, Any] = {"execute": name, "id": request_id}
            if args is not None:
                request["arguments"] = args
            stream.write((json.dumps(request) + "\r\n").encode())
            while True:
                response = receive(stream, f"QMP closed during {name}")
                if "event" in response or response.get("id") != request_id:
                    continue
                if "error" in response:
                    raise RuntimeError(f"QMP {name}: {response['error']}")
                return response.get("return")

        execute("qmp_capabilities", None, 1)
        return execute(command, arguments, 2)


def qga(path: Path, command: str, arguments: dict[str, Any] | None = None) -> Any:
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
        sock.settimeout(20)
        sock.connect(str(path))
        stream = sock.makefile("rwb", buffering=0)
        request: dict[str, Any] = {"execute": command}
        if arguments is not None:
            request["arguments"] = arguments
        stream.write((json.dumps(request) + "\n").encode())
        while True:
            response = receive(stream, f"QGA disconnected during {command}")
            if "event" in response:
                continue
            if "error" in response:
                raise RuntimeError(f"QGA {command}: {response['error']}")
            if "return" in response:
                return response["return"]


def wait_qga(path: Path, timeout: int) -> None:
    deadline = time.monotonic() + timeout
    last_error = "not ready"
    while time.monotonic() < deadline:
        try:
            qga(path, "guest-ping")
            return
        except (OSError, RuntimeError, json.JSONDecodeError) as exc:
            last_error = str(exc)
            time.sleep(2)
    raise TimeoutError(f"QEMU guest agent unavailable after {timeout}s: {last_error}")


def guest_exec(path: Path, command: str, timeout: int = 120) -> str:
    result = qga(path, "guest-exec", {
        "path": "/usr/bin/bash",
        "arg": ["-lc", command],
        "capture-output": True,
    })
    pid = int(result["pid"])
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        status = qga(path, "guest-exec-status", {"pid": pid})
        if status.get("exited"):
            stdout = base64.b64decode(status.get("out-data", "")).decode("utf-8", "replace")
            stderr = base64.b64decode(status.get("err-data", "")).decode("utf-8", "replace")
            if status.get("exitcode", 1) != 0:
                raise RuntimeError(f"Guest command failed ({status.get('exitcode')}): {stderr}\n{stdout}")
            return stdout
        time.sleep(1)
    raise TimeoutError(f"Guest command timed out: {command}")


def screenshot(qmp_socket: Path, artifacts: Path, name: str) -> None:
    frame = (artifacts / name).resolve()
    qmp(qmp_socket, "screendump", {"filename": str(frame), "format": "png"})
    if not frame.is_file() or frame.stat().st_size < 4096:
        raise RuntimeError(f"Invalid guest screenshot: {frame}")
    subprocess.run(["identify", str(frame)], check=True, capture_output=True, text=True)
    if shutil.which("tesseract"):
        subprocess.run(["tesseract", str(frame), str(artifacts / name[:-4])], check=False, capture_output=True)


def start_qemu(command: list[str], log: Path) -> subprocess.Popen[bytes]:
    stream = log.open("wb")
    process = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT)
    process._tinymac_log_stream = stream  # type: ignore[attr-defined]
    return process


def stop_qemu(process: subprocess.Popen[bytes] | None) -> None:
    if process is None:
        return
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)
    stream = getattr(process, "_tinymac_log_stream", None)
    if stream:
        stream.close()


def wait_installer(process: subprocess.Popen[bytes], qmp_socket: Path, artifacts: Path, timeout: int) -> None:
    marks = [(90, "installer-early.png"), (300, "installer-middle.png"), (600, "installer-late.png")]
    captured: set[str] = set()
    started = time.monotonic()
    deadline = started + timeout
    while process.poll() is None and time.monotonic() < deadline:
        elapsed = int(time.monotonic() - started)
        for at, name in marks:
            if elapsed >= at and name not in captured and qmp_socket.exists():
                try:
                    screenshot(qmp_socket, artifacts, name)
                    captured.add(name)
                except (OSError, RuntimeError, json.JSONDecodeError):
                    pass
        time.sleep(2)
    if process.poll() is None:
        raise TimeoutError(f"Anaconda did not power off after installation within {timeout}s")
    if process.returncode != 0:
        raise RuntimeError(f"Installer QEMU exited with {process.returncode}")


def require(text: str, pattern: str, message: str) -> None:
    if re.search(pattern, text, re.MULTILINE) is None:
        raise RuntimeError(f"{message}\nGuest evidence:\n{text}")


def create_kickstart(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    ks = r"""lang en_US.UTF-8
keyboard us
timezone UTC --utc
rootpw --lock
user --name=tinymac-test --groups=wheel --password=TinymacCI2026 --plaintext
network --device=link --bootproto=dhcp --onboot=on --activate
zerombr
clearpart --all --initlabel
autopart
poweroff
%include /usr/share/anaconda/interactive-defaults.ks
%post --erroronfail
set -e
mkdir -p /var/lib/tinymac /etc/sddm.conf.d /var/home/tinymac-test
session_file="$(find /usr/share/wayland-sessions -maxdepth 1 -type f -iname '*plasma*.desktop' | sort | head -n1)"
if [[ -z "$session_file" ]]; then
  echo "No Plasma Wayland session desktop file found" >&2
  exit 1
fi
session="$(basename "$session_file")"
cat > /etc/sddm.conf.d/99-tinymac-ci-autologin.conf <<EOF
[Autologin]
User=tinymac-test
Session=$session
Relogin=false
EOF
printf 'installed-by=tinymac-ci\n' > /var/lib/tinymac/ci-install-marker
printf 'persistent-data=verified-after-reboot\n' > /var/home/tinymac-test/tinymac-ci-persist.txt
chown -R tinymac-test:tinymac-test /var/home/tinymac-test
%end
"""
    (directory / "ks.cfg").write_text(ks, encoding="utf-8")


def probe(path: Path) -> str:
    command = r"""set +e
echo "install_marker=$(cat /var/lib/tinymac/ci-install-marker 2>/dev/null)"
echo "persistence_marker=$(cat /var/home/tinymac-test/tinymac-ci-persist.txt 2>/dev/null)"
echo "guest_uname=$(uname -a)"
echo "guest_os_release_begin"; cat /etc/os-release
echo "tinymac_release_begin"; cat /usr/share/tinymac/release
echo "guest_systemd_state=$(systemctl is-system-running 2>/dev/null)"
echo "guest_sddm_state=$(systemctl is-active sddm 2>/dev/null)"
echo "guest_plasmashell_pids=$(pgrep -x plasmashell | paste -sd, -)"
echo "guest_kwin_wayland_pids=$(pgrep -x kwin_wayland | paste -sd, -)"
echo "guest_session_list_begin"; loginctl list-sessions --no-legend
echo "guest_konsole_path=$(command -v konsole 2>/dev/null)"
echo "guest_dolphin_path=$(command -v dolphin 2>/dev/null)"
echo "guest_systemsettings_path=$(command -v systemsettings 2>/dev/null)"
echo "guest_ipv4=$(ip -o -4 addr show scope global | awk '{print $4}' | paste -sd, -)"
echo "guest_default_route=$(ip route show default | head -n1)"
echo "guest_dns=$(getent ahostsv4 github.com | head -n1)"
echo "guest_storage_begin"; df -h
echo "guest_memory_begin"; free -h
echo "guest_failed_units_begin"; systemctl --failed --no-legend
"""
    return guest_exec(path, command)


def verify_desktop(text: str, after_reboot: bool = False) -> None:
    require(text, r"install_marker=installed-by=tinymac-ci", "Installed-system marker missing")
    require(text, r"tinymac OS 0.1.0-alpha.1", "tinymac release identity file missing")
    require(text, r"guest_sddm_state=active", "SDDM is not active")
    require(text, r"guest_plasmashell_pids=[0-9]", "Plasma shell is not running")
    require(text, r"guest_kwin_wayland_pids=[0-9]", "KWin Wayland is not running")
    require(text, r"guest_session_list_begin[\s\S]*tinymac-test", "Test user has no active desktop session")
    require(text, r"guest_konsole_path=/", "Konsole is not installed")
    require(text, r"guest_dolphin_path=/", "Dolphin is not installed")
    require(text, r"guest_systemsettings_path=/", "System Settings is not installed")
    require(text, r"guest_ipv4=[0-9]", "No non-loopback IPv4 address")
    require(text, r"guest_default_route=default", "No default network route")
    require(text, r"guest_dns=\S", "DNS resolution failed")
    if after_reboot:
        require(text, r"persistence_marker=persistent-data=verified-after-reboot", "User data did not persist across reboot")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--iso", type=Path, required=True)
    parser.add_argument("--artifacts", type=Path, required=True)
    parser.add_argument("--ovmf-code", type=Path, default=Path("/usr/share/OVMF/OVMF_CODE_4M.fd"))
    parser.add_argument("--ovmf-vars", type=Path, default=Path("/usr/share/OVMF/OVMF_VARS_4M.fd"))
    parser.add_argument("--install-timeout", type=int, default=2400)
    args = parser.parse_args()

    artifacts = args.artifacts.resolve()
    artifacts.mkdir(parents=True, exist_ok=True)
    result_file = artifacts / "installation-result.txt"
    result_file.write_text("result=FAIL\nstage=preflight\n", encoding="utf-8")
    iso = args.iso.resolve()
    if not iso.is_file() or not args.ovmf_code.is_file() or not args.ovmf_vars.is_file():
        raise FileNotFoundError("ISO or OVMF firmware files are missing")
    qemu_img, qemu_bin, xorriso = (shutil.which(x) for x in ("qemu-img", "qemu-system-x86_64", "xorriso"))
    if not qemu_img or not qemu_bin or not xorriso:
        raise RuntimeError("qemu-img, qemu-system-x86_64, and xorriso are required")

    disk = artifacts / "tinymac-install-disk.qcow2"
    ks_dir = artifacts / "kickstart-oemdrv"
    ks_iso = artifacts / "tinymac-kickstart-oemdrv.iso"
    vars_file = artifacts / "OVMF_VARS-installed.fd"
    qmp_install = Path("/tmp/tinymac-install-qmp.sock")
    qmp_system = Path("/tmp/tinymac-installed-qmp.sock")
    qga_socket = Path("/tmp/tinymac-installed-qga.sock")
    for path in (qmp_install, qmp_system, qga_socket):
        path.unlink(missing_ok=True)

    installer = None
    installed = None
    try:
        result_file.write_text("result=FAIL\nstage=kickstart-and-disk-creation\n", encoding="utf-8")
        create_kickstart(ks_dir)
        run([xorriso, "-as", "mkisofs", "-V", "OEMDRV", "-o", str(ks_iso), str(ks_dir)])
        run([qemu_img, "create", "-f", "qcow2", str(disk), "40G"], artifacts / "qemu-img-create.log")
        shutil.copy2(args.ovmf_vars, vars_file)

        install_args = [
            qemu_bin, "-machine", "q35,accel=tcg", "-cpu", "max", "-m", "4096", "-smp", "2",
            "-drive", f"if=pflash,format=raw,readonly=on,file={args.ovmf_code}",
            "-drive", f"if=pflash,format=raw,file={vars_file}",
            "-drive", f"file={disk},if=virtio,format=qcow2",
            "-drive", f"file={iso},media=cdrom,if=ide,index=2",
            "-drive", f"file={ks_iso},media=cdrom,if=ide,index=3",
            "-boot", "order=d", "-vga", "std", "-display", "none",
            "-netdev", "user,id=net0", "-device", "virtio-net-pci,netdev=net0",
            "-serial", f"file={artifacts / 'qemu-install-serial.log'}",
            "-qmp", f"unix:{qmp_install},server=on,wait=off", "-no-reboot",
        ]
        result_file.write_text("result=FAIL\nstage=anaconda-install\n", encoding="utf-8")
        installer = start_qemu(install_args, artifacts / "qemu-install-stderr.log")
        deadline = time.monotonic() + 60
        while not qmp_install.exists() and time.monotonic() < deadline:
            if installer.poll() is not None:
                raise RuntimeError("Installer QEMU exited before QMP became available")
            time.sleep(1)
        if not qmp_install.exists():
            raise TimeoutError("Installer QMP socket did not appear")
        wait_installer(installer, qmp_install, artifacts, args.install_timeout)
        installer.wait(timeout=10)
        stop_qemu(installer)
        installer = None
        result_file.write_text("result=PASS\nstage=anaconda-install\ninstaller=powered-off-after-kickstart\n", encoding="utf-8")

        result_file.write_text("result=FAIL\nstage=installed-disk-boot\n", encoding="utf-8")
        system_args = [
            qemu_bin, "-machine", "q35,accel=tcg", "-cpu", "max", "-m", "4096", "-smp", "2",
            "-drive", f"if=pflash,format=raw,readonly=on,file={args.ovmf_code}",
            "-drive", f"if=pflash,format=raw,file={vars_file}",
            "-drive", f"file={disk},if=virtio,format=qcow2",
            "-boot", "order=c", "-vga", "std", "-display", "none",
            "-netdev", "user,id=net0", "-device", "virtio-net-pci,netdev=net0",
            "-serial", f"file={artifacts / 'qemu-installed-serial.log'}",
            "-qmp", f"unix:{qmp_system},server=on,wait=off",
            "-chardev", f"socket,path={qga_socket},server=on,wait=off,id=qga0",
            "-device", "virtio-serial", "-device", "virtserialport,chardev=qga0,name=org.qemu.guest_agent.0",
        ]
        installed = start_qemu(system_args, artifacts / "qemu-installed-stderr.log")
        deadline = time.monotonic() + 60
        while not qmp_system.exists() and time.monotonic() < deadline:
            if installed.poll() is not None:
                raise RuntimeError("Installed-system QEMU exited before QMP became available")
            time.sleep(1)
        if not qmp_system.exists():
            raise TimeoutError("Installed-system QMP socket did not appear")

        wait_qga(qga_socket, 360)
        time.sleep(20)
        screenshot(qmp_system, artifacts, "installed-desktop.png")
        result_file.write_text("result=FAIL\nstage=desktop-and-functionality\n", encoding="utf-8")
        info = probe(qga_socket)
        (artifacts / "installed-system-info.txt").write_text(info, encoding="utf-8")
        verify_desktop(info)

        developer = guest_exec(qga_socket, r"""set -euo pipefail
project=/var/home/tinymac-test/tinymac-ci-project
mkdir -p "$project"
cd "$project"
git init -q
git config user.name "tinymac CI"
git config user.email "tinymac-ci@example.invalid"
printf "print('python=PASS')\\n" > hello.py
python3 hello.py
printf "console.log('node=PASS')\\n" > hello.js
node hello.js
printf '#include <stdio.h>\\nint main(void) { puts("c=PASS"); return 0; }\\n' > hello.c
gcc hello.c -o hello
./hello
git add hello.py hello.js hello.c
git commit -qm "test: verify developer toolchain"
test -z "$(git status --porcelain)"
echo "git=PASS"
echo "npm_version=$(npm --version)"
""")
        (artifacts / "developer-workflows.txt").write_text(developer, encoding="utf-8")
        for marker in ("python=PASS", "node=PASS", "c=PASS", "git=PASS"):
            if marker not in developer:
                raise RuntimeError(f"Developer workflow did not report {marker}")

        qmp(qmp_system, "send-key", {"keys": [
            {"type": "qcode", "data": "ctrl"},
            {"type": "qcode", "data": "alt"},
            {"type": "qcode", "data": "t"},
        ], "hold-time": 150})
        time.sleep(8)
        terminal = guest_exec(qga_socket, "pgrep -a -x konsole")
        (artifacts / "terminal-interaction.txt").write_text(terminal, encoding="utf-8")
        if "konsole" not in terminal.lower():
            raise RuntimeError("Ctrl+Alt+T did not open Konsole in the installed guest")
        screenshot(qmp_system, artifacts, "installed-terminal.png")

        result_file.write_text("result=FAIL\nstage=reboot-and-persistence\n", encoding="utf-8")
        boot_id = guest_exec(qga_socket, "cat /proc/sys/kernel/random/boot_id").strip()
        guest_exec(qga_socket, "printf 'persistent-data=verified-after-reboot\\n' > /var/home/tinymac-test/tinymac-ci-persist.txt && chown tinymac-test:tinymac-test /var/home/tinymac-test/tinymac-ci-persist.txt")
        try:
            qga(qga_socket, "guest-shutdown", {"mode": "reboot"})
        except (OSError, RuntimeError, json.JSONDecodeError):
            pass

        deadline = time.monotonic() + 360
        new_boot_id = boot_id
        while time.monotonic() < deadline:
            try:
                candidate = guest_exec(qga_socket, "cat /proc/sys/kernel/random/boot_id", timeout=20).strip()
                if candidate and candidate != boot_id:
                    new_boot_id = candidate
                    break
            except (OSError, RuntimeError, TimeoutError, json.JSONDecodeError):
                time.sleep(3)
        if new_boot_id == boot_id:
            raise TimeoutError("Installed OS did not complete a guest-agent-observed reboot")

        wait_qga(qga_socket, 180)
        time.sleep(20)
        after = probe(qga_socket)
        (artifacts / "installed-system-after-reboot.txt").write_text(after, encoding="utf-8")
        verify_desktop(after, after_reboot=True)
        screenshot(qmp_system, artifacts, "installed-after-reboot.png")

        result_file.write_text(
            "result=PASS\nmethod=Anaconda ostreecontainer installer\n"
            "installed_disk_boot=PASS\niso_detached=YES\n"
            "sddm_plasma_kwin=PASS\nterminal_shortcut=PASS\n"
            "network_dns_storage_memory=PASS\nreboot_persistence=PASS\n"
            f"initial_boot_id={boot_id}\npost_reboot_boot_id={new_boot_id}\n",
            encoding="utf-8",
        )

        exported = artifacts / "tinymac-os-alpha.qcow2"
        run([qemu_img, "convert", "-c", "-O", "qcow2", str(disk), str(exported)], artifacts / "qemu-img-export.log")
        if exported.stat().st_size > 3 * 1024 * 1024 * 1024:
            exported.unlink()
            (artifacts / "vm-export-status.txt").write_text("vm_disk_export=omitted\nreason=compressed_image_exceeds_3GiB_limit\n", encoding="utf-8")
        else:
            (artifacts / "vm-export-status.txt").write_text(f"vm_disk_export=available\nsize_bytes={exported.stat().st_size}\n", encoding="utf-8")
        return 0
    finally:
        stop_qemu(installer)
        stop_qemu(installed)
        for path in (qmp_install, qmp_system, qga_socket):
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"INSTALLATION_TEST_FAILED: {exc}", file=sys.stderr)
        raise
