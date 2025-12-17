import os
import threading
import streamlit as st
from langchain_groq import ChatGroq
from telegram import Update
from telegram.ext import ( Updater,CommandHandler, MessageHandler, filters, ContextTypes, ApplicationBuilder)

# Ambientação

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# API telegram

telegram_bot_token = os.getenv("telegram_bot_token")

# Criar modelo 

chat = ChatGroq(
    model = "llama-3.1-8b-instant",
    temperature = 0,
)

# função para interagir com o chatbot

def conversar(pergunta:str) -> str:
    res = chat.invoke([
        ("system", "Você é um assistente."),
        ("human", pergunta)
    ])
    return res.content

# Função para lidar com as mensagens recebidas
async def handle_message(update: Update,
        context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        """ Óla eu sou um chatbot. Estou
          processando sua menssagem...
          Envie uma mensagem e aguarde a resposta.""")
    
async def responder(update: Update,
        context: ContextTypes.DEFAULT_TYPE) -> None:
    pergunta = update.message.text
    resposta = conversar(pergunta)   
    await update.message.reply_text(resposta)

def iniciar_bot() -> None:
    # Criar aplicação do bot
    application = ApplicationBuilder().token(
        telegram_bot_token).build()
    
    # Adicionar manipuladorews de comando e mensagens
    application.add_handler(
        CommandHandler("start", handle_message))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND,
        responder))
    
    #iniciar o bot

    application.run_polling()

def iniciar_streamlit():
    st.set_page_config(page_title="Bot online", layout = "centered")
    st.title("Telegram bot online")
    st.success("O bot está rodando via polling")
    st.markdown(
        """
Este web Service existe apenas para manter o bot ativo no render free.

Fale com o bot pelo telegram
"""
    )

if "bot iniciado" not in st.session_state:
    st.session_state.bot_iniciado = True
    threading.Thread(target = iniciar_bot,
                     daemon = True).start()
    
iniciar_streamlit()
    