import paho.mqtt.client as mqtt
import time
import random
import json

broker = "10.110.18.11"
port = 1883
topic = "gss/sensores"

# Cria o objeto que dara a conexao e envio das mensagens MQTT
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

#Estabelece conexao com o broker usando IP, porta e tempo de keepalive
client.connect(broker, port, 60) 


while True:
    dados = {
    "sensor": "Sensor",
    "temperatura": round(random.uniform(20, 30), 2),
    "umidade": round(random.uniform(40, 90), 2),
    "pressao": round(random.uniform(980, 1040), 2),
    "umidade_solo": round(random.uniform(10, 80), 2),
    "co2": round(random.uniform(400, 2000), 2),
    "unidade_temp": "C",
    "unidade_umidade": "%",
    "unidade_pressao": "hPa",
    "unidade_solo": "%",
    "unidade_co2": "ppm",
    "timestamp": time.time()
}
    
    mensagem = json.dumps(dados)
    
    client.publish(topic, mensagem)
    
    print(f"Enviado: {mensagem}")
    
    time.sleep(16)