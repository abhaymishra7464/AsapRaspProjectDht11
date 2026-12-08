
import time


def read_sensor():

    import board
    import adafruit_dht

    dht = adafruit_dht.DHT11(
        board.D4,
        use_pulseio=False
    )

    try:
        for attempt in range(3):
            try:
                temperature = dht.temperature
                humidity = dht.humidity

                if temperature is not None and humidity is not None:
                    return temperature, humidity

            except RuntimeError as error:
                print("Sensor reading error:", error)

            time.sleep(2)

        return None, None

    finally:
        dht.exit()
