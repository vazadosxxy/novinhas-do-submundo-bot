
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
)

TOKEN = os.environ["BOT_TOKEN"]
PORT = int(os.environ.get("PORT", "10000"))
WEBHOOK_URL = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")


async def inicio(update: Update, context):
    teclado = [
        [InlineKeyboardButton("💙 GRUPO VIP", callback_data="vip")],
        [InlineKeyboardButton("💚 CONTEÚDO EXCLUSIVO", callback_data="conteudo")]
    ]

    mensagem = (
        "🔓 𝑨𝑹𝑬𝑨 𝑷𝑹𝑰𝑽𝑨𝑫𝑨 𝑭𝑶𝑰 𝑫𝑬𝑺𝑻𝑹𝑨𝑵𝑪𝑨𝑫𝑨 𝑵𝑼𝑵𝑪𝑨 𝑽𝑨𝒁𝑶𝑼 𝑫𝑬𝑺𝑺𝑬 𝑱𝑬𝑰𝑻𝑶.\n\n"
        

        "😈 𝑽𝑨𝒁4𝑫𝑶𝑺 𝑺3𝑪𝑹𝑬𝑻𝑶𝑺\n\n"
        

        "😈 𝑪𝑨𝑺𝑬𝑰𝑹𝑶𝑺+18\n\n"
        

        "😈 𝑷𝑹𝑶1𝑩1𝑫1𝑵𝑯@+𝑷𝑹𝑶1𝑩1𝑫@\n\n"
        

        "😈 𝑭𝑳𝑨𝑮𝑹𝑨𝑺 𝑵𝑨 𝑼𝑵𝑰𝑽𝑬𝑹𝑺𝑰𝑫𝑨𝑫𝑬\n\n"
        

        "😈 𝑨𝑴𝑨𝑫𝑶𝑹𝑬𝑺+18 𝑻𝑹𝑨𝑰𝑪𝑶𝑬𝑺\n\n"
        

        "😈 𝑮𝑶𝑺𝑻𝑶𝑺𝑨𝑺 𝑩𝑨𝑰𝑿𝑨 𝑹𝑬𝑵𝑫𝑨 *18\n\n"
        

        "😈 𝑰𝑵𝑪3𝑺𝑻𝑶+18 𝑺𝑬𝑪𝑹3𝑻0 𝑹𝑬𝑨𝑳+18 — 𝑭𝑰𝑪𝑻𝑰́𝑪𝑰𝑶\n\n"
        

        "😈 𝑪𝑨𝑴𝑬𝑹𝑨𝑺 𝑬𝑺𝑪𝑶𝑵𝑫𝑰𝑫𝑨𝑺\n\n"
        

        "😈 𝑹𝑬𝑺𝑰𝑫𝑬𝑵𝑪𝑰𝑨𝑰𝑺 +18 𝑬 𝑴𝑼𝑰𝑻𝑶 𝑴𝑨𝑰𝑺...\n\n"
        

        "🎁 𝑩𝑶𝑵𝑼𝑺 𝑰𝑴𝑬𝑫𝑰𝑨𝑻𝑶: +𝑫𝑬 150 𝑴𝑰𝑳 𝑽𝑰𝑫𝑬𝑶𝑺𝑴𝑨𝑲𝑨𝑩𝑹𝑶𝑺 🤫\n\n"
        

        "🔥 𝑫𝑶𝑾𝑵𝑳𝑶𝑨𝑫 𝑫𝑬 𝑴𝑰𝑫𝑰𝑨𝑺 𝑳𝑰𝑩𝑬𝑹𝑨𝑫𝑶 ✅\n\n"
        

        "🔥 𝑨𝑻𝑼𝑨𝑳𝑰𝒁𝑨𝑫𝑶 𝑻𝑶𝑫𝑶𝑺 𝑶𝑺 𝑫𝑰𝑨𝑺 ✅\n\n"
        

        "🔥 𝑨𝑪𝑬𝑺𝑺𝑶 𝑰𝑴𝑬𝑫𝑰𝑨𝑻𝑶 ✅\n\n"
        

        "🔥 𝑮𝑨𝑹𝑨𝑵𝑻𝑰𝑨 𝑻𝑬𝑺𝑨𝑶 𝑬 𝑮𝑶𝒁𝑬 𝑮𝑶𝑺𝑻𝑶𝒁𝑶 ✅\n\n"
        

        "🔥 𝑨𝑪𝑬𝑺𝑺𝑨𝑹 𝑼𝑳𝑻𝑰𝑴𝑨𝑺 𝑽𝑨𝑮𝑨𝑺 ✅\n\n"

        

        "💳 𝑬𝒔𝒄𝒐𝒍𝒉𝒂 𝒖𝒎 𝒑𝒍𝒂𝒏𝒐:"
    )

    await update.message.reply_text(
        mensagem,
        reply_markup=InlineKeyboardMarkup(teclado)
    )


async def botoes(update: Update, context):
    query = update.callback_query
    await query.answer()

    if query.data == "vip":
        mensagem = "💙 Você escolheu o Grupo VIP!"
    elif query.data == "conteudo":
        mensagem = "💚 Você escolheu Conteúdo Exclusivo!"
    else:
        mensagem = "Opção inválida."

    await query.edit_message_text(mensagem)


def main():
    bot = Application.builder().token(TOKEN).build()

    bot.add_handler(CommandHandler("start", inicio))
    bot.add_handler(CallbackQueryHandler(botoes))

    bot.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path="telegram",
        webhook_url=f"{WEBHOOK_URL}/telegram"
    )


if __name__ == "__main__":
    main()
