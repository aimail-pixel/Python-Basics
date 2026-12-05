import asyncio
import logging

from amqtt.broker import Broker

# py -m pip install amqtt

CONFIG = {
    "listeners": {
        "default": {
            "type": "tcp",
            "bind": "127.0.0.1:1883",
        }
    },
    "plugins": {
        "amqtt.plugins.authentication.AnonymousAuthPlugin": {
            "allow_anonymous": True,
        },
        "amqtt.plugins.sys.broker.BrokerSysPlugin": {
            "sys_interval": 10,
        },
    },
}


async def main():
    broker = Broker(CONFIG)
    await broker.start()
    print("MQTT broker listening on 127.0.0.1:1883. Press Ctrl+C to stop.")
    try:
        await asyncio.Event().wait()
    finally:
        await broker.shutdown()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass