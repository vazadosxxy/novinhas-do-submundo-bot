import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.environ["BOT_TOKEN"]
PORT = int(os.environ.get("PORT", "10000"))
WEBHOOK_URL = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Os nomes e descrições podem ser editados pelo administrador.
# Pagamentos e entrega automática de arquivos ainda não estão ativados.
PLANS = {
    "plan_1": {
        "name": "MENSAL SECRETO",
        "description": "Acesso mensal ao catálogo.",
    },
    "plan_2": {
        "name": "NOVINHAS + MEGA PASTA",
        "description": "Acesso ao catálogo e às coleções disponíveis.",
    },
    "plan_3": {
        "name": "LIBERAR 25 VÍDEOS",
        "description": "Pacote com até 25 vídeos disponíveis.",
    },
}

WELCOME = (
    "✨ BEM-VINDO(A)!\n\n"
    "🔥 ACESSO EXCLUSIVO\n\n"
    "📥 Conteúdos organizados\n"
    "🔄 Atualizações frequentes\n"
    "⚡ Acesso às opções disponíveis\n\n"
    "💳 Escolha uma opção abaixo:"
)


def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔥 MENSAL SECRETO", callback_data="plan_1")],
        [InlineKeyboardButton("💙 NOVINHAS + MEGA PASTA", callback_data="plan_2")],
        [InlineKeyboardButton("❤️ PACOTE 25 VÍDEOS", callback_data="plan_3")],
        [InlineKeyboardButton("📚 VER CATÁLOGO", callback_data="catalog")],
        [InlineKeyboardButton("ℹ️ INFORMAÇÕES", callback_data="info")],
    ])


def back_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ VOLTAR AO MENU", callback_data="home")]
    ])


async def inicio(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        await update.message.reply_text(WELCOME, reply_markup=main_keyboard())


async def botoes(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    data = query.data or ""

    if data == "home":
        await query.edit_message_text(WELCOME, reply_markup=main_keyboard())
        return

    if data in PLANS:
        plan = PLANS[data]
        message = (
            "✨ RESUMO DA OPÇÃO ✨\n\n"
            f"📦 {plan['name']}\n"
            f"{plan['description']}\n\n"
            "Em breve: mais detalhes sobre esta opção."
        )
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ ESCOLHER OUTRA OPÇÃO", callback_data="home")],
        ])
        await query.edit_message_text(message, reply_markup=keyboard)
        return

    if data == "catalog":
        await query.edit_message_text(
            "📚 CATÁLOGO\n\nAs categorias e os conteúdos disponíveis aparecerão aqui.",
            reply_markup=back_keyboard(),
        )
        return

    if data == "info":
        await query.edit_message_text(
            "ℹ️ INFORMAÇÕES\n\nConsulte as opções disponíveis pelo menu principal.",
            reply_markup=back_keyboard(),
        )
        return

    await query.edit_message_text(
        "Opção não reconhecida.", reply_markup=back_keyboard()
    )


async def erro(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.exception("Erro ao processar atualização", exc_info=context.error)


def main() -> None:
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", inicio))
    app.add_handler(CallbackQueryHandler(botoes))
    app.add_error_handler(erro)

    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path="telegram",
        webhook_url=f"{WEBHOOK_URL}/telegram",
    )


if __name__ == "__main__":
    main()
