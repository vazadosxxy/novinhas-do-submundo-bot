
import os
import asyncio
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

NOME = "🌸 NOV1NHAS DO SUBMUNDO"

MENSAGENS = [
    "🔥 Plano VITALÍCIO + 10 BONUS 🎁",
    "💀 25 VIPS BANIDOS EXCLUSIVO 💀",
    "😈 Confira os planos disponíveis!"
]

async def inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    teclado = [
        [InlineKeyboardButton("💙 GRUPO VIP", callback_data="vip")],
        [InlineKeyboardButton("💚 CONTEÚDO EXCLUSIVO", callback_data="conteudo")]
    ]

    await update.message.reply_text(
        f"🌸 Bem-vindo ao {NOME}!\n\n"
        "Escolha uma opção abaixo:",
        reply_markup=InlineKeyboardMarkup(teclado)
    )

async def botoes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data in ["vip", "conteudo"]:
        await query.edit_message_text(
            "🌸 Você escolheu uma opção exclusiva!\n\n"
            "Os planos estarão disponíveis em breve."
        )

async def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("Configure a variável BOT_TOKEN")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", inicio))
    app.add_handler(CallbackQueryHandler(botoes))

    print("Bot NOV1NHAS DO SUBMUNDO iniciado!")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
