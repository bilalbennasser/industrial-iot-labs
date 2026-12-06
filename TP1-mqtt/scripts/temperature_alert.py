import json
import paho.mqtt.client as mqtt

def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe("acme/+/+/air/telemetrie")
    print("Surveillance de la temperature active")

def on_message(client, userdata, msg):
    data = json.loads(msg.payload)
    if data["temperature"] > 30:
        print(f"ALERTE : {data['temperature']} °C - {msg.topic}")
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect, client.on_message = on_connect, on_message
client.connect("localhost", 1883, 60)
client.loop_forever()
