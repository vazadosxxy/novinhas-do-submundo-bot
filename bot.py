import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# Configure BOT_TOKEN and RENDER_EXTERNAL_URL in Render > Environment.
TOKEN = os.environ["BOT_TOKEN"]
PORT = int(os.environ.get("PORT", "10000"))
WEBHOOK_URL = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Three plan buttons; payment processing is intentionally off for now.
PLANS = {
    "plan_1": {"name": "MENSAL SECRETO", "description": "Acesso mensal ao catálogo autorizado."},
    "plan_2": {"name": "NOVINHAS + MEGA PASTA", "description": "Acesso ao catálogo e coleções autorizadas."},
    "plan_3": {"name": "LIBERAR 25 VÍDEOS", "description": "Pacote com até 25 vídeos publicados com autorização."},
}

WELCOME = (
    "✨ BEM-VINDO(A) AO CONTEÚDO EXCLUSIVO!\n\n"
    "Aqui você encontra materiais publicados por seus criadores, "
    "com autorização e acesso organizado.\n\n"
    "📥 Acesso às mídias disponíveis\n"
    "🔄 Catálogo atualizado\n"
    "🔞 Conteúdo adulto somente para maiores de 18 anos\n\n"
    "Escolha uma opção abaixo:"
)


def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔥 MENSAL SECRETO", callback_data="plan_1")],
        [InlineKeyboardButton("💙 NOVINHAS + MEGA PASTA", callback_data="plan_2")],
        [InlineKeyboardButton("❤️ PACOTE 25 VÍDEOS", callback_data="plan_3")],
        [InlineKeyboardButton("📚 Ver catálogo", callback_data="catalog")],
        [InlineKeyboardButton("ℹ️ Informações", callback_data="info")],
    ])


def back_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Voltar ao menu", callback_data="home")]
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
        text = (
            "✨ RESUMO DO PLANO ✨\n\n"
            f"📦 Plano: {plan['name']}\n"
            f"{plan['description']}\n\n"
            "ℹ️ A etapa de pagamento ainda não está ativada. "
            "A integração de pagamento será adicionada posteriormente."
        )
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ Escolher outro plano", callback_data="home")],
        ])
        await query.edit_message_text(text, reply_markup=keyboard)
        return

    if data == "catalog":
        text = (
            "📚 CATÁLOGO\n\n"
            "As categorias e mídias serão cadastradas pelo administrador.\n"
            "Somente serão aceitos vídeos e imagens de adultos que tenham "
            "autorizado expressamente a publicação e distribuição."
        )
        await query.edit_message_text(text, reply_markup=back_keyboard())
        return

    if data == "info":
        text = (
            "ℹ️ INFORMAÇÕES\n\n"
            "Acesso destinado exclusivamente a maiores de 18 anos.\n"
            "O catálogo deve conter apenas material legal, consensual e "
            "publicado com autorização dos titulares.\n\n"
            "O pagamento e a liberação automática ainda não estão configurados."
        )
        await query.edit_message_text(text, reply_markup=back_keyboard())
        return

    await query.edit_message_text("Opção não reconhecida.", reply_markup=back_keyboard())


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
