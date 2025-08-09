# 📌 Instagram Video Yuklab Beruvchi Bot

Instagram post va reel videolarini tez va oson yuklab beruvchi Telegram bot.

---

## 🚀 Ishga tushirish

### 1. Talablar
- **Python 3.10+** (yoki undan yuqori)
- Internetga ulangan server yoki kompyuter

### 2. Kutubxonalarni o‘rnatish
Terminalda quyidagilarni yozing:
```bash
pip install python-telegram-bot yt-dlp
```

### 3. Sozlamalar
`bot.py` ichida quyidagilarni o‘zgartiring:
- `TOKEN` → Bot tokeningiz (BotFather’dan olasiz)
- `ADMIN_ID` → O‘z Telegram ID’ingiz
- `CHANNEL_ID` → Videolar yuklanadigan kanal ID’si *(minus bilan boshlanadi: `-100...`)*

### 4. Botni ishga tushirish
```bash
python bot.py
```

---

## 💡 Foydalanish

### Oddiy foydalanuvchi:
1. Botga Instagram **post** yoki **reel** linkini yuboring.
2. Bot videoni yuklab beradi.
3. Har bir videoning ostida 📌 **Botni ulashish** tugmasi bo‘ladi.

### Admin:
- `/admin` buyrug‘i orqali:
  - 📊 Statistika ko‘rish
  - 📢 Reklama yuborish

---

## ⚙ Xususiyatlar
- 📥 **Instagram videolarini tez yuklab berish**
- 📦 **Cache orqali qayta ishlatish** (server yukini kamaytiradi)
- 🔒 **Xatolikni foydalanuvchiga oddiy ko‘rsatish** (developer loglari yashiriladi)
- 📌 **Har bir videoning ostida ulashish tugmasi**

---

## 📜 Litsenziya
Ushbu loyiha shaxsiy foydalanish uchun mo‘ljallangan. Muallif ruxsatisiz tijorat maqsadida tarqatish taqiqlanadi.
