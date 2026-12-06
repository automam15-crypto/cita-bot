from flask import Flask, request
import requests, threading, time

app = Flask(__name__)
TOKEN = "9101714453:AAFllHLs_feFQs_mIq0pE3NBO05NnOo3W-4"
URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
ADMIN_ID = 9150138785

subscribed = set([ADMIN_ID])

def send(chat_id, text):
    try:
        requests.post(URL, json={"chat_id": chat_id, "text": text}, timeout=10)
    except Exception as e:
        print(e)

def check_cita():
    last = ""
    while True:
        try:
            # كنراقبو صفحة Cita Previa
            r = requests.get("https://sede.administracionespublicas.gob.es/icpplus/citar", timeout=15)
            text = r.text
            # إلا تبدل المحتوى بزاف، غالبا كاين شي جديد
            if last != "" and len(text) != len(last):
                for cid in subscribed:
                    send(cid, "🔔 ALERTA! Puede que se haya abierto cita en Granada - Toma Huellas!\nEntra rapido:\nhttps://sede.administracionespublicas.gob.es/icpplus/citar")
            last = text
            print("Check OK, len:", len(text))
        except Exception as e:
            print("Check error:", e)
        time.sleep(300)  # كل 5 دقايق

threading.Thread(target=check_cita, daemon=True).start()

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
            msg = "Hola! Soy el bot de Cita Granada ✅\n\n/id - ver tu ID\n/avisar - avisarte cuando haya cita\n/cita - link para pedir cita"
        elif text == "/id":
            msg = f"Tu ID es: {chat_id}"
        elif text == "/avisar":
            subscribed.add(chat_id)
            msg = "✅ Ya estas suscrita! Te avisare cuando se abra cita de Toma Huellas en Granada."
        elif text == "/cita":
            msg = "🔗 Pide tu cita aqui:\nhttps://sede.administracionespublicas.gob.es/icpplus/citar\n\nElige: Granada > Toma de Huellas"
        elif text == "/test":
            msg = "✅ Test OK - El sistema de avisos funciona!"
            send(chat_id, "🔔 PRUEBA: Si te llega esto, los avisos funcionan!")
        else:
            msg = f"Recibido: {text}"
        send(chat_id, msg)
    return "ok"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
