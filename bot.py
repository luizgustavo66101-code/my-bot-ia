> Sem nome:
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
# Importa a função do arquivo brain.py que você acabou de criar
from brain import gerar_resposta 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Olá! Meu cérebro via OpenRouter está ativado. Pode perguntar!")

async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto_recebido = update.message.text
    # Faz o bot mostrar "digitando..." no Telegram para parecer mais humano
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    
    # Envia a pergunta do usuário para o arquivo brain.py resolver
    resposta_ia = gerar_resposta(texto_recebido)
    
    # Responde ao usuário no Telegram
    await update.message.reply_text(resposta_ia)

def main():
    # O Replit vai ler o Token direto do cadeado de segurança
    TOKEN = os.environ.get("TELEGRAM_TOKEN")
    
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))
    
    print("Bot rodando...")
    application.run_polling()

  if name == "main":
    main()
