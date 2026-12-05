from flask import Flask, request
import requests, os

app = Flask(__name__)
TOKEN = "9101714453:AAFllHLs_feFQs_mIq0pE3NBO05NnOo3W-4"
URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

@app.route('/')
def home():
    return "Bot Cita - ACTIVO ✅"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    print(data)
    if data and "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")
        if text == "/start":
            msg = "Hola! Soy el bot de Cita ✅ Estoy funcionando!"
        else:
            msg = f"Recibido: {text}"
        requests.post(URL, json={"chat_id": chat_id, "text": msg})
    return "ok"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
