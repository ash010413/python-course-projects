import os
import smtplib
import time
from datetime import datetime, timezone

import requests


latitude = float(os.environ["LATITUDE"])
longitude = float(os.environ["LONGITUDE"])


def is_iss_overhead():
    response = requests.get("http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    position = response.json()["iss_position"]
    iss_latitude = float(position["latitude"])
    iss_longitude = float(position["longitude"])

    return (
        latitude - 5 <= iss_latitude <= latitude + 5
        and longitude - 5 <= iss_longitude <= longitude + 5
    )


def is_night():
    response = requests.get(
        "https://api.sunrise-sunset.org/json",
        params={"lat": latitude, "lng": longitude, "formatted": 0},
    )
    response.raise_for_status()
    results = response.json()["results"]
    sunrise = int(results["sunrise"].split("T")[1].split(":")[0])
    sunset = int(results["sunset"].split("T")[1].split(":")[0])
    current_hour = datetime.now(timezone.utc).hour
    return current_hour >= sunset or current_hour <= sunrise


def send_alert():
    email_address = os.environ["EMAIL_ADDRESS"]
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(
            user=email_address,
            password=os.environ["EMAIL_APP_PASSWORD"],
        )
        connection.sendmail(
            from_addr=email_address,
            to_addrs=os.environ["ALERT_RECIPIENT"],
            msg="Subject: Look up\n\nThe ISS is overhead and the sky is dark.",
        )


while True:
    if is_iss_overhead() and is_night():
        send_alert()
    time.sleep(60)
