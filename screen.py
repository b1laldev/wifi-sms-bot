"""Qurilmaning o'z fizik ekranini boshqarish: har 5 soniyada
standart holat (SSID/parol/signal — qurilmaning o'zi ko'rsatadigan ekran)
bilan oxirgi kelgan SMS matni orasida almashtirib turadi.

MUHIM: qurilmani ADB orqali ekranini qanday boshqarish (qaysi servis,
qaysi buyruq/socket) HALI ANIQLANMAGAN — bu qism qurilma ulanib,
`logcat`/`dumpsys`/`service list` orqali tekshirilgandan keyin
to'ldiriladi. Hozircha faqat tsikl tuzilishi tayyor.
"""
from __future__ import annotations

import threading
import time

import device_link
import storage

CYCLE_SECONDS = 5.0


def _show_default_screen() -> None:
    """Qurilmaning o'z standart ekranini (SSID/parol/signal) qaytaradi.

    TODO: haqiqiy buyruqni qurilmani ADB orqali tekshirgandan keyin
    yozish kerak (masalan `service call ...` yoki maxsus intent/broadcast).
    """
    raise NotImplementedError("Qurilma ulanib, ekran boshqaruvi aniqlangandan keyin to'ldiriladi")


def _show_sms_screen(sender: str, body: str) -> None:
    """Oxirgi kelgan SMS'ni ekranga chiqaradi.

    TODO: haqiqiy buyruqni qurilmani ADB orqali tekshirgandan keyin
    yozish kerak.
    """
    raise NotImplementedError("Qurilma ulanib, ekran boshqaruvi aniqlangandan keyin to'ldiriladi")


def _loop() -> None:
    showing_default = True
    while True:
        try:
            if showing_default:
                _show_default_screen()
            else:
                latest = storage.get_latest_message()
                if latest is not None:
                    _show_sms_screen(latest.sender, latest.body)
                else:
                    _show_default_screen()
        except NotImplementedError:
            pass
        except Exception as exc:  # noqa: BLE001
            print(f"[screen] xato: {exc}")

        showing_default = not showing_default
        time.sleep(CYCLE_SECONDS)


def start() -> None:
    threading.Thread(target=_loop, daemon=True).start()
