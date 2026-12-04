# wifi-sms-bot

Android asosidagi 4G WiFi pocket router'ga **ADB (USB)** orqali ulanib,
SIM'ga kelgan SMS'larni (masalan tasdiqlash kodlarini) avtomatik ravishda
**Telegram bot**'ga forward qiluvchi va qurilmaning o'z fizik ekranida
oxirgi SMS'ni ko'rsatuvchi skript.

## Qanday ishlaydi

Qurilmada oddiy `shell` foydalanuvchisida SMS'larni to'g'ridan-to'g'ri
o'qish uchun ruxsat yo'q (va root ham yo'q), lekin firmware har bir kelgan
SMS'ni tizim logiga (`logcat`) ochiq matn holida yozib qo'yadi. Skript bu
logni ADB orqali muntazam o'qib, yangi SMS'larni aniqlaydi va:

1. mahalliy SQLite faylida saqlaydi (dublikat bo'lmasligi uchun),
2. Telegram bot orqali sizga yuboradi,
3. qurilmaning o'z ekranida har 5 soniyada standart holat (SSID/parol/signal)
   bilan oxirgi kelgan SMS matni orasida almashtirib ko'rsatadi.

## O'rnatish

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

`.env` faylini to'ldiring:

- `TELEGRAM_BOT_TOKEN` — bot tokeni (@BotFather orqali olinadi)
- `TELEGRAM_CHAT_ID` — sizning chat ID'ingiz (botga bir marta `/start`
  yozgandan keyin `https://api.telegram.org/bot<TOKEN>/getUpdates` orqali
  topiladi)

Qurilmani USB kabel bilan ulang, so'ng tekshiring:

```bash
python3 doctor.py
```

Hammasi tayyor bo'lsa, ishga tushiring:

```bash
python3 main.py
```

## Ekranni boshqarish — hozirgi holat

`screen.py` faylida tsikl tuzilishi (5 soniyada bir almashish) tayyor,
lekin **qurilmaning fizik ekranini ADB orqali qanday boshqarish (qaysi
servis/buyruq) hali aniqlanmagan** — bu qism qurilma ulanib,
`python3 inspect_screen.py` orqali tekshirilgandan keyin to'ldiriladi.
Shu bosqichgacha `screen.py` hech narsa qilmaydi (xato chiqarmaydi, lekin
ekranga ham chiqarmaydi).

## Fayllar

| Fayl | Vazifasi |
| --- | --- |
| `main.py` | Asosiy tsikl: logcat'ni o'qiydi, Telegram'ga yuboradi, ekran tsiklini ishga tushiradi |
| `android_sms.py` | ADB ulanish + logcat'dan SMS ajratib olish |
| `device_link.py` | Butun dastur bo'ylab yagona, lock bilan himoyalangan ADB ulanish |
| `adb_tcp.py` | ADB orqali qurilma ichidagi TCP portlarga xom so'rov yuborish (kerak bo'lsa) |
| `forward.py` | Telegram'ga xabar yuborish |
| `storage.py` | SQLite — kelgan SMS'larni saqlash |
| `screen.py` | Fizik ekran tsikli (hozircha TODO qismi bor) |
| `inspect_screen.py` | Ekranni boshqaruvchi servisni topish uchun diagnostika skripti |
| `doctor.py` | ADB ulanishini tekshirish |
| `usb_backend_fix.py` | macOS'da libusb kutubxonasini avtomatik topish |

## Talablar

| Narsa | Izoh |
| --- | --- |
| macOS yoki Linux | |
| Python 3.9 yoki undan yuqori | |
| Qurilmadan kompyuterga **data** USB kabeli | Faqat quvvatlash kabeli ishlamaydi |
| Telegram bot tokeni | @BotFather orqali olinadi |
