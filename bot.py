
import os
from flask import Flask, request
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

TOKEN = os.environ["BOT_TOKEN"]
PORT = int(os.environ.get("PORT", 10000))

app_web = Flask(__name__)
bot_app = Application.builder().token(TOKEN).build()

MENSAGENS = [
    "🌸 Conheça nossos planos exclusivos!",
    "🔥 Confira as opções disponíveis!",
    "💚 Seu acesso começa após a confirmação do pagamento!"
]

async def inicio(update: Update, context):
    teclado = [
        [InlineKeyboardButton("💙 GRUPO VIP", callback_data="vip")],
        [InlineKeyboardButton("💚 CONTEÚDO EXCLUSIVO", callback_data="conteudo")]
    ]

    await update.message.reply_text(
        "🌸 NOV1NHAS DO SUBMUNDO\n\nEscolha sua opção:",
        reply_markup=InlineKeyboardMarkup(teclado)
    )

async def botoes(update: Update, context):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text(
        "🌸 Você selecionou uma opção!\n\n"
        "Os planos e pagamentos estarão disponíveis em breve."
    )

bot_app.add_handler(CommandHandler("start", inicio))
bot_app.add_handler(CallbackQueryHandler(botoes))

@app_web.get("/")
def inicio_web():
    return "NOV1NHAS DO SUBMUNDO - Bot online!"

@app_web.post("/webhook")
def webhook():
    dados = request.get_json(force=True)
    update = Update.de_json(dados, bot_app.bot)

    import asyncio
    asyncio.run(bot_app.process_update(update))

    return "OK", 200

@app_web.get("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    import asyncio
    from threading import Thread

    async def iniciar():
        await bot_app.initialize()
        await bot_app.start()

        await bot_app.bot.set_webhook(
            os.environ["WEBHOOK_URL"] + "/webhook"
        )

    asyncio.run(iniciar())

    app_web.run(host="0.0.0.0", port=PORT)
