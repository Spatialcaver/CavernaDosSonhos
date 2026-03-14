from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from .models import Assinante

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    # Cria ou busca o assinante no banco
    assinante, created = Assinante.objects.get_or_create(
        telegram_id=user.id,
        defaults={'nome': user.full_name, 'username': user.username}
    )
    
    if assinante.is_ativo:
        await update.message.reply_text(f"Olá {user.first_name}! Você já é VIP. Seus dias restantes: {assinante.dias_restantes()}")
    else:
        keyboard = [[InlineKeyboardButton("Assinar VIP 🚀", callback_data='assinar')]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(
            "Bem-vindo! Você ainda não tem acesso ao conteúdo exclusivo. Deseja assinar?",
            reply_markup=reply_markup
        )