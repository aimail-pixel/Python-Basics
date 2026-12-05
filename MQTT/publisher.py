import random
import time
import paho.mqtt.client as mqtt

TOPIC = "classroom/temperature"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("127.0.0.1", 1883)
client.loop_start()

try:
    while True:
        temperature = f"{random.uniform(24, 30):.1f}"
        message = client.publish(TOPIC, temperature, qos=1)
        message.wait_for_publish()
        print(f"Published {temperature} °C")
        time.sleep(2)
except KeyboardInterrupt:
    pass
finally:
    client.disconnect()
    client.loop_stop()