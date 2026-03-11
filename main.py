import datetime
import asyncio
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

# TOKEN BOT KAMU
TOKEN = '8675903736:AAGFsFiI9a0CZdX-aDXeRE7ycCSNSrjxxB0'
FILE_GRUP = "grup_sholat.txt"

def simpan_id_grup(chat_id):
    chat_id = str(chat_id)
    if not os.path.exists(FILE_GRUP):
        open(FILE_GRUP, "w").close()
    with open(FILE_GRUP, "r") as f:
        ids = f.read().splitlines()
    if chat_id not in ids:
        with open(FILE_GRUP, "a") as f:
            f.write(chat_id + "\n")
        return True
    return False

def ambil_semua_grup():
    if not os.path.exists(FILE_GRUP): return []
    with open(FILE_GRUP, "r") as f:
        return f.read().splitlines()

async def alarm_sholat(context: ContextTypes.DEFAULT_TYPE):
    # JADWAL SHOLAT (Bisa kamu ubah di sini)
    jadwal = {"Subuh": "04:45", "Dzuhur": "12:15", "Ashar": "15:30", "Maghrib": "18:15", "Isya": "19:30"}
    while True:
        sekarang = datetime.datetime.now().strftime("%H:%M")
        if sekarang in jadwal.values():
            nama_sholat = [k for k, v in jadwal.items() if v == sekarang][0]
            for gid in ambil_semua_grup():
                try:
                    await context.bot.send_message(chat_id=gid, text=f"📢 Waktunya {nama_sholat}! Mari sholat berjamaah. 🕋🌸")
                except: continue
            await asyncio.sleep(60)
        await asyncio.sleep(30)

async def pantau_grup(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat.type in ["group", "supergroup"]:
        if simpan_id_grup(update.message.chat_id):
            await update.message.reply_text("✅ Grup ini Terdaftar di Alarm Princess Kirana!")

async def mulai(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Masukkan aku ke grup agar aku bisa mencatat jadwal sholat untuk grupmu!")

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Menjalankan alarm di latar belakang
    if not hasattr(app, 'job_started'):
        asyncio.create_task(alarm_sholat(app))
        app.job_started = True
    
    app.add_handler(CommandHandler("start", mulai))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), pantau_grup))
    
    print("--- BOT PRINCESS KIRANA AKTIF ---")
    await app.initialize()
    await app.start_polling()
    while True: await asyncio.sleep(1)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
