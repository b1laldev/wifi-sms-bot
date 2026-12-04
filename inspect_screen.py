#!/usr/bin/env python3
"""Qurilmaning fizik ekranini kim/qaysi servis boshqarishini topish uchun
dastlabki tekshiruv — bir martalik diagnostika skripti.

Ishlatish: python3 inspect_screen.py
"""
import sys

from android_sms import connect


def run_shell(device, cmd: str) -> str:
    try:
        return device.shell(cmd, transport_timeout_s=15)
    except Exception as exc:  # noqa: BLE001
        return f"[xato: {exc}]"


def main() -> int:
    print("Ulanmoqda...")
    device = connect(auth_timeout_s=10)
    print("ULANDI.\n")

    print("=== Ishlab turgan processlar (screen/lcd/display/oled/panel so'zlari) ===")
    ps = run_shell(device, "ps -A 2>/dev/null || ps")
    for line in ps.splitlines():
        if any(k in line.lower() for k in ("screen", "lcd", "display", "oled", "panel", "himi")):
            print(line)

    print("\n=== O'rnatilgan paketlar (himi/lcd/screen/display so'zlari) ===")
    pkgs = run_shell(device, "pm list packages")
    for line in pkgs.splitlines():
        if any(k in line.lower() for k in ("himi", "lcd", "screen", "display")):
            print(line)

    print("\n=== /dev ichida screen/lcd/fb/oled nomli fayllar ===")
    print(run_shell(device, "ls -la /dev | grep -iE 'screen|lcd|fb|oled|disp'"))

    print("\n=== /sys ichida qidiruv (screen/lcd/oled) ===")
    print(run_shell(device, "find /sys -iname '*lcd*' -o -iname '*oled*' -o -iname '*screen*' 2>/dev/null | head -40"))

    print("\n=== service list (lcd/screen/display so'zlari) ===")
    services = run_shell(device, "service list")
    for line in services.splitlines():
        if any(k in line.lower() for k in ("lcd", "screen", "display", "himi")):
            print(line)

    return 0


if __name__ == "__main__":
    sys.exit(main())
