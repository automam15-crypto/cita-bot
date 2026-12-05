from flask import Flask, request
import requests, os, threading, time

app = Flask(__name__)
TOKEN = "9101714453:AAFllHLs_feFQs_mIq0pE3NBO05NnOo3W-4"
URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

# هنا غادي يتسجلو الناس اللي بغاو التنبيه
subscribed = set()

def send(chat_id, text):
    requests.post(URL, json={"chat_id": chat_id, "text": text})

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
            msg = "Hola! Soy el bot de Cita Granada ✅\n\nComandos:\n/id - ver tu ID\n/avisar - avisarte cuando haya cita\n/cita - link para pedir cita"
        elif text == "/id":
            msg = f"Tu ID es: {chat_id}\nCopialo y mandaselo a la admin."
        elif text == "/avisar":
            subscribed.add(chat_id)
            msg = "✅ Ya estas suscrita! Te avisare cuando se abra cita de Toma Huellas en Granada."
        elif text == "/cita":
            msg = "🔗 Pide tu cita aqui:\nhttps://sede.administracionespublicas.gob.es/icpplus/citar\n\nElige: Granada > Toma de Huellas"
        else:
            msg = f"Recibido: {text}"
        send(chat_id, msg)
    return "ok"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
