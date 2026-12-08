
import time
import platform

from firebase_upload import upload_reading


# Change to True on Raspberry Pi
USE_SENSOR = platform.system() == "Linux"

# Upload interval
INTERVAL = 5


def main():

    print("Raspberry Pi DHT11 + Firebase Project")
    print("-------------------------------------")

    if USE_SENSOR:
        from sensor import read_sensor
        print("Mode: Actual DHT11 Sensor")

    else:
        print("Mode: Windows Dummy Testing")

    try:

        while True:

            if USE_SENSOR:
                temperature, humidity = read_sensor()

                if temperature is None or humidity is None:
                    print("Sensor unavailable. Retrying...")
                    time.sleep(INTERVAL)
                    continue

            else:
                temperature = 28.5
                humidity = 65.0

            print("\nTemperature:", temperature, "°C")
            print("Humidity:", humidity, "%")

            upload_reading(temperature, humidity)

            print("Next reading in", INTERVAL, "seconds...")

            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print("\nProgram stopped by user.")

    
if __name__ == "__main__":
    main()
