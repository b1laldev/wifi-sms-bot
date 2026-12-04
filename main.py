#!/usr/bin/env python3
"""WiFi router'dagi SIM'ga kelgan SMS'larni ADB/logcat orqali o'qib:

  1) mahalliy SQLite'da saqlaydi,
  2) Telegram bot'ga forward qiladi,
  3) qurilmaning o'z fizik ekranida har 5 soniyada standart holat va
     oxirgi kelgan SMS orasida almashtirib ko'rsatadi.
"""
from __future__ import annotations

import os
import time

from dotenv import load_dotenv

load_dotenv()

import device_link  # noqa: E402
import screen  # noqa: E402
import storage  # noqa: E402
from android_sms import parse_sms_log  # noqa: E402
from forward import format_message, send_telegram  # noqa: E402


def run() -> None:
    poll_interval = float(os.getenv("POLL_INTERVAL", "5"))
    bot_token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]

    storage.init_db()
    screen.start()

    last_id = storage.get_last_sms_id()
    bootstrapped = last_id > 0

    while True:
        try:
            raw = device_link.shell("logcat -d -v time 2>&1")
        except Exception as exc:  # noqa: BLE001
            print(f"ADB aloqasi yo'q ({exc}), {poll_interval}s dan keyin qayta urinamiz...")
            time.sleep(poll_interval)
            continue

        if not bootstrapped:
            # Birinchi ishga tushganda logcat'da turgan ESKI SMS'larni forward
            # qilmaymiz — faqat shu paytdan keyingi eng katta id'ni asos qilib olamiz.
            existing = parse_sms_log(raw)
            last_id = max((m.sms_id for m in existing), default=0)
            bootstrapped = True
            print(f"Boshlang'ich holat: last_sms_id={last_id} (eski SMS'lar o'tkazib yuborildi)")
        else:
            messages = [m for m in parse_sms_log(raw) if m.sms_id > last_id]
            messages.sort(key=lambda m: m.sms_id)

            for sms in messages:
                sent_ok = send_telegram(bot_token, chat_id, format_message(sms))
                storage.save_message(sms.sms_id, sms.sender, sms.timestamp, sms.body, sent_ok)
                last_id = sms.sms_id
                status = "forward qilindi" if sent_ok else "saqlandi (Telegram'ga yuborilmadi)"
                print(f"{status}: {sms.sender} -> {sms.body!r}")

        time.sleep(poll_interval)


if __name__ == "__main__":
    run()
