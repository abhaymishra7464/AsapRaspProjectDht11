
import requests
from datetime import datetime, timezone

FIREBASE_URL = "https://rasp-sensor-project-default-rtdb.firebaseio.com/"


def upload_reading(temperature, humidity):

    url = FIREBASE_URL + "readings.json"

    data = {
        "temperature": temperature,
        "humidity": humidity,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    try:
        response = requests.post(
            url,
            json=data,
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        print("Data uploaded successfully!")
        print("Firebase Record ID:", result.get("name"))
        print("Uploaded Data:", data)

        return True

    except requests.exceptions.RequestException as error:
        print("Firebase upload failed:", error)
        return False
