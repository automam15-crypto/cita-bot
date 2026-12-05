from flask import Flask
import threading, time, requests

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot Cita - ACTIVO ✅"

def check_cita():
    while True:
        try:
            print("Revisando cita...")
            # Aqui va la logica de cita
        except Exception as e:
            print(e)
        time.sleep(60)

threading.Thread(target=check_cita, daemon=True).start()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
