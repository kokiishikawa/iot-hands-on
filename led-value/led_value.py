import json
import time
import logging

from awscrt import mqtt
from awsiot import mqtt_connection_builder
from gpiozero import PWMLED
from common.const import Const


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

led = PWMLED(Const.LED_PIN)


def on_message(topic, payload, **kwargs):
    """受け取った値(on / off)で LED を点灯・消灯する"""
    try:
        state = json.loads(payload)["state"]
    except (ValueError, TypeError, KeyError):
        logger.warning(f"値を読めませんでした: {payload}")
        return

    if state == "on":
        led.value = Const.BRIGHTNESS
    elif state == "off":
        led.off()
    else:
        logger.warning(f"不明な値です: {state}")
        return
    logger.info(f"受信: {topic} state={state}")


def main():
    conn = mqtt_connection_builder.mtls_from_path(
        endpoint=Const.ENDPOINT,
        cert_filepath=f"{Const.CERT_DIR}/device.pem.crt",
        pri_key_filepath=f"{Const.CERT_DIR}/private.pem.key",
        ca_filepath=f"{Const.CERT_DIR}/AmazonRootCA1.pem",
        client_id=Const.CLIENT_ID,
        clean_session=False,
        keep_alive_secs=30,
    )

    logger.info("接続中...")
    conn.connect().result()
    logger.info("接続しました")

    future, _ = conn.subscribe(
        topic=Const.TOPIC, qos=mqtt.QoS.AT_LEAST_ONCE, callback=on_message
    )
    future.result()
    logger.info(f"購読中: {Const.TOPIC}(Ctrl+Cで終了)")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        led.off()
        conn.disconnect().result()
        logger.info("切断しました")


if __name__ == "__main__":
    main()
