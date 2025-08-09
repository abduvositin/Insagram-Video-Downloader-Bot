import os
import yt_dlp
import time
import shutil
import json
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

# === CONFIG ===
TOKEN = "8427426136:AAGNoawBZFgG7dwkj8g2zZYRxP_ICX02r5o"
ADMIN_ID = 6857787949
CHANNEL_ID = -1002689998835  # o'z kanal ID'ingni yozing

CACHE_FILE = "video_cache.json"

def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_cache(cache):
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    context.bot_data.setdefault("users", {})[user.id] = user.full_name
    await update.message.reply_text(
        f"👋 Salom, {user.first_name}!\n📎 Instagram video linkini yuboring."
    )

# === ADMIN PANEL ===
async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return await update.message.reply_text("❌ Siz admin emassiz.")

    keyboard = [
        [InlineKeyboardButton("📊 Statistika", callback_data="stats")],
        [InlineKeyboardButton("📣 Reklama yuborish", callback_data="broadcast")]
    ]
    await update.message.reply_text(
        "🛠 Admin paneliga xush kelibsiz.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "stats":
        if query.from_user.id != ADMIN_ID:
            return await query.edit_message_text("❌ Siz admin emassiz.")
        total = len(context.bot_data.get("users", {}))
        await query.edit_message_text(f"📊 Foydalanuvchilar soni: {total}")

    elif query.data == "broadcast":
        if query.from_user.id == ADMIN_ID:
            context.user_data["broadcast"] = True
            await query.message.reply_text("✍️ Reklama xabarini yuboring:")
        else:
            await query.edit_message_text("❌ Siz admin emassiz.")

def download_instagram_video(url: str, user_id: int):
    output_path = f"downloads/{user_id}/video.%(ext)s"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    ydl_opts = {
        "outtmpl": output_path,
        "format": "mp4",
        "quiet": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        if not os.path.exists(filename):
            raise FileNotFoundError("Fayl topilmadi!")
        duration = time.strftime("%M:%S", time.gmtime(info.get("duration", 0)))
        filesize = os.path.getsize(filename) / (1024 * 1024)
        return filename, duration, f"{filesize:.2f} MB"


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    user_id = update.effective_user.id
    bot_username = (await context.bot.get_me()).username
    cache = load_cache()

    if context.user_data.get("broadcast") and user_id == ADMIN_ID:
        count = 0
        for uid in context.bot_data.get("users", {}):
            try:
                await context.bot.send_message(chat_id=uid, text=text)
                count += 1
            except:
                pass
        context.user_data["broadcast"] = False
        return await update.message.reply_text(f"✅ {count} ta foydalanuvchiga yuborildi.")

    if "instagram.com" in text:
        loading_msg = await update.message.reply_text("📥 Yuklanmoqda, kuting...")

        try:
            if text in cache:
                keyboard = InlineKeyboardMarkup([[
                    InlineKeyboardButton("📌 Botni ulashish", url=f"https://t.me/{bot_username}")
                ]])
                await update.message.reply_video(
                    video=cache[text],
                    caption=f"📥 @{bot_username} orqali yuklab olindi!",
                    reply_markup=keyboard
                )
            else:
                filename, duration, size = download_instagram_video(text, user_id)

                sent_msg = await context.bot.send_video(
                    chat_id=CHANNEL_ID,
                    video=open(filename, "rb"),
                    caption=f"📥 Yuklab olindi!\n⏱ Davomiyligi: {duration}\n📦 Hajmi: {size}"
                )
                file_id = sent_msg.video.file_id

                cache[text] = file_id
                save_cache(cache)

                keyboard = InlineKeyboardMarkup([[
                    InlineKeyboardButton("📌 Botni ulashish", url=f"https://t.me/{bot_username}")
                ]])

                await update.message.reply_video(
                    video=file_id,
                    caption=f"📥 @{bot_username} orqali yuklab olindi!",
                    reply_markup=keyboard
                )
                shutil.rmtree(f"downloads/{user_id}")

            await loading_msg.delete()

        except Exception:
            await loading_msg.delete()
            await update.message.reply_text("❌ Nomalum xatolik yuz berdi.")

    else:
        await update.message.reply_text("❗ Faqat Instagram linkini yuboring.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()

if __name__ == "__main__":
    main()
