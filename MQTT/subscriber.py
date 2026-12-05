import paho.mqtt.client as mqtt

#py -m pip install "paho-mqtt>=2,<3"

TOPIC = "classroom/temperature"


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code.is_failure:
        print(f"Connection failed: {reason_code}")
        return
    client.subscribe(TOPIC)


def on_subscribe(client, userdata, mid, reason_codes, properties):
    print(f"Listening on {TOPIC}")


def on_message(client, userdata, message):
    temperature = message.payload.decode("utf-8")
    print(f"{message.topic} → {temperature} °C")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_subscribe = on_subscribe
client.on_message = on_message

client.connect("127.0.0.1", 1883)
client.loop_forever()