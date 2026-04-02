from flask import Flask, jsonify, render_template, send_from_directory
import paho.mqtt.client as mqtt
import json
import threading
import requests
from flask_cors import CORS

broker = "10.110.18.11"
port = 1883
topic = "gss/sensores"
API_KEY = "RJEJPOMIY439033K"
channel_id = "3323167"

dados = {
    "sensor": "Sensor",
    "temperatura": 0,
    "umidade": 0,
    "pressao": 0,
    "umidade_solo": 0,
    "co2": 0,
    "timestamp": 0
}

app = Flask(__name__)
CORS(app)

def enviar_dadosThingSpeak(temperatura, umidade, pressao, umidade_solo, co2):
    
    url = f"https://api.thingspeak.com/update?api_key={API_KEY}&field1={temperatura}&field2={umidade}&field3={pressao}&field4={umidade_solo}&field5={co2}"
    
    resposta = requests.get(url)
    
    entry = int(resposta.text)

    if (entry > 0 ):
        print("Dados enviados ao ThingSpeak")
    else:
        print("Erro ao enviar dados ao ThingSpeak")


def on_message(client, userdata, msg):
    global dados;
    mensagem = msg.payload.decode()
    
    if not mensagem:
        print("Mensagem vazia recebida, ignorando...")
        return

    dados = json.loads(mensagem)
    print(f"Dados Recebidos: {dados}")
    
    enviar_dadosThingSpeak(dados['temperatura'], dados['umidade'], dados['pressao'], dados['umidade_solo'], dados['co2'])

def subscriberMQTT():
    
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    client.connect(broker, port, 60)

    client.subscribe(topic)

    client.on_message = on_message

    client.loop_forever()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sensores")
def sansores():
    global dados
    return jsonify(dados)


if __name__ == "__main__":
    t = threading.Thread(target=subscriberMQTT, daemon=True)
    t.start()
    app.run(host="0.0.0.0", port=5050, debug=True, use_reloader=False)