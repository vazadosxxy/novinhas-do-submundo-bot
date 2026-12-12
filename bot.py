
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

    await update.message.reply_text(
        "🌸 NOVINHAS DO SUBMUNDO\n\nEscolha sua opção:",
        reply_markup=InlineKeyboardMarkup(teclado)
    )


async def botoes(update: Update, context):
    query = update.callback_query
    await query.answer()

    if query.data == "vip":
        mensagem = "💙 Você escolheu o Grupo VIP!"
    else:
        mensagem = "💚 Você escolheu Conteúdo Exclusivo!"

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
