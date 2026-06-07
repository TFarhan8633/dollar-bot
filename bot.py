import requests
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = '8833500521:AAHvtwMa-4KWI6raXZvFQSa3qUZZmpPfRzg'

def get_prices():
    try:
        # قیمت دلار به تومان
        usd_resp = requests.get('https://api.priceto.day/v1/latest/irr/usd')
        usd_data = usd_resp.json()
        usd_toman = round(usd_data.get('price', 0) / 10)

        # قیمت TON به دلار
        ton_resp = requests.get('https://api.coingecko.com/api/v3/simple/price?ids=the-open-network&vs_currencies=usd')
        ton_data = ton_resp.json()
        ton_usd = ton_data.get('the-open-network', {}).get('usd', 0)
        
        ton_toman = round(ton_usd * usd_toman)

        return usd_toman, ton_usd, ton_toman
    except:
        return "خطا", "خطا", "خطا"

async def send_prices(context: ContextTypes.DEFAULT_TYPE):
    chat_id = context.job.chat_id
    usd_toman, ton_usd, ton_toman = get_prices()
    
    text = f"""💰 **قیمت لحظه‌ای دلار و TON**

🟢 دلار: **{usd_toman:,} تومان**

🔵 TON: **{ton_usd} دلار** ≈ **{ton_toman:,} تومان**

⏰ هر ساعت خودکار ارسال می‌شود"""
    
    await context.bot.send_message(chat_id=chat_id, text=text, parse_mode='Markdown')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    await update.message.reply_text("✅ بات فعال شد!\nاز این به بعد هر ساعت قیمت دلار و TON رو **خودکار** برات می‌فرستم.")
    
    context.job_queue.run_repeating(send_prices, interval=3600, first=10, chat_id=chat_id)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == '__main__':
    main()
