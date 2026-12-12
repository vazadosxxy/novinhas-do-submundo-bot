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

# Edite os nomes e descrições abaixo quando tiver os conteúdos autorizados.
PLANS = {
    "plan_1": ("🔥 MENSAL SECRETO", "Acesso ao catálogo durante o período contratado."),
    "plan_2": ("💙 NOVINHAS + MEGA PASTA", "Acesso às coleções incluídas nesta opção."),
    "plan_3": ("❤️ LIBERAR 25 VÍDEOS", "Pacote com até 25 vídeos disponíveis."),
}

# Catálogo demonstrativo: substitua os exemplos por mídias próprias ou licenciadas.
CATALOG = {
    "colecoes": {
        "title": "📁 COLEÇÕES",
        "items": [
            ("colecao_1", "Coleção 01", "Coleção de demonstração. Conteúdo autorizado."),
            ("colecao_2", "Coleção 02", "Coleção de demonstração. Conteúdo autorizado."),
        ],
    },
    "novidades": {
        "title": "✨ NOVIDADES",
        "items": [
            ("novidade_1", "Novidade 01", "Novidade de demonstração. Conteúdo autorizado."),
        ],
    },
    "destaques": {
        "title": "⭐ DESTAQUES",
        "items": [
            ("destaque_1", "Destaque 01", "Conteúdo em destaque de demonstração."),
        ],
    },
}

# Preencha com file_id do Telegram quando tiver os vídeos autorizados.
# Exemplo: MEDIA["colecao_1"] = {"type": "video", "file_id": "BAAC..."}
MEDIA = {}

WELCOME = (
    "✨ BEM-VINDO(A)!\n\n"
    "🔥 ACESSO EXCLUSIVO\n\n"
    "📚 Catálogo organizado\n"
    "✨ Novidades e coleções\n"
    "⚡ Opções de acesso disponíveis\n\n"
    "💳 Escolha uma opção abaixo:"
)


def home_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(name, callback_data=key)]
        for key, (name, _) in PLANS.items()
    ] + [
        [InlineKeyboardButton("📚 VER CATÁLOGO", callback_data="catalog")],
        [InlineKeyboardButton("ℹ️ INFORMAÇÕES", callback_data="info")],
    ])


def back_keyboard(destination="home"):
    label = "⬅️ VOLTAR AO MENU" if destination == "home" else "⬅️ VOLTAR AO CATÁLOGO"
    return InlineKeyboardMarkup([[InlineKeyboardButton(label, callback_data=destination)]])


def catalog_keyboard():
    rows = [
        [InlineKeyboardButton(data["title"], callback_data=f"cat:{key}")]
        for key, data in CATALOG.items()
    ]
    rows.append([InlineKeyboardButton("⬅️ VOLTAR AO MENU", callback_data="home")])
    return InlineKeyboardMarkup(rows)


def category_keyboard(category_key):
    category = CATALOG[category_key]
    rows = [
        [InlineKeyboardButton(item[1], callback_data=f"item:{item[0]}")]
        for item in category["items"]
    ]
    rows.append([InlineKeyboardButton("⬅️ VOLTAR ÀS CATEGORIAS", callback_data="catalog")])
    return InlineKeyboardMarkup(rows)


def find_catalog_item(item_id):
    for category_key, category in CATALOG.items():
        for item in category["items"]:
            if item[0] == item_id:
                return category_key, item
    return None, None


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text(WELCOME, reply_markup=home_keyboard())


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data or ""

    if data == "home":
        await query.edit_message_text(WELCOME, reply_markup=home_keyboard())
        return

    if data in PLANS:
        name, description = PLANS[data]
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ ESCOLHER OUTRA OPÇÃO", callback_data="home")],
            [InlineKeyboardButton("📚 VER CATÁLOGO", callback_data="catalog")],
        ])
        await query.edit_message_text(
            f"✨ RESUMO DA OPÇÃO ✨\n\n📦 {name}\n\n{description}\n\nSelecione como deseja continuar:",
            reply_markup=keyboard,
        )
        return

    if data == "catalog":
        await query.edit_message_text(
            "📚 CATÁLOGO\n\nEscolha uma categoria:",
            reply_markup=catalog_keyboard(),
        )
        return

    if data.startswith("cat:"):
        category_key = data.split(":", 1)[1]
        category = CATALOG.get(category_key)
        if not category:
            await query.edit_message_text("Categoria não encontrada.", reply_markup=back_keyboard("catalog"))
            return
        await query.edit_message_text(
            f"{category['title']}\n\nEscolha um item para ver os detalhes:",
            reply_markup=category_keyboard(category_key),
        )
        return

    if data.startswith("item:"):
        item_id = data.split(":", 1)[1]
        category_key, item = find_catalog_item(item_id)
        if not item:
            await query.edit_message_text("Item não encontrado.", reply_markup=back_keyboard("catalog"))
            return
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("▶️ ACESSAR CONTEÚDO", callback_data=f"media:{item_id}")],
            [InlineKeyboardButton("⬅️ VOLTAR À CATEGORIA", callback_data=f"cat:{category_key}")],
        ])
        await query.edit_message_text(
            f"🎬 {item[1]}\n\n{item[2]}",
            reply_markup=keyboard,
        )
        return

    if data.startswith("media:"):
        item_id = data.split(":", 1)[1]
        media = MEDIA.get(item_id)
        if not media:
            await query.edit_message_text(
                "Este conteúdo ainda não foi cadastrado.\n\nVolte ao catálogo para escolher outro item.",
                reply_markup=back_keyboard("catalog"),
            )
            return
        try:
            if media["type"] == "video":
                await context.bot.send_video(chat_id=query.message.chat_id, video=media["file_id"])
            elif media["type"] == "document":
                await context.bot.send_document(chat_id=query.message.chat_id, document=media["file_id"])
            else:
                await query.message.reply_text("Tipo de mídia não configurado.")
        except Exception:
            logger.exception("Falha ao enviar mídia")
            await query.message.reply_text("Não foi possível enviar este conteúdo agora.")
        return

    if data == "info":
        await query.edit_message_text(
            "ℹ️ INFORMAÇÕES\n\nConsulte os planos e o catálogo pelo menu principal.",
            reply_markup=back_keyboard(),
        )
        return

    await query.edit_message_text("Opção não reconhecida.", reply_markup=back_keyboard())


async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.exception("Erro ao processar atualização", exc_info=context.error)


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_error_handler(on_error)
    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path="telegram",
        webhook_url=f"{WEBHOOK_URL}/telegram",
    )


if __name__ == "__main__":
    main()
