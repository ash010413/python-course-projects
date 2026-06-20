import os

import requests
from twilio.rest import Client


api_key = os.environ["OPENWEATHER_API_KEY"]
account_sid = os.environ["TWILIO_ACCOUNT_SID"]
auth_token = os.environ["TWILIO_AUTH_TOKEN"]

parameters = {
    "lat": float(os.environ["LATITUDE"]),
    "lon": float(os.environ["LONGITUDE"]),
    "appid": api_key,
    "exclude": "current,minutely,daily",
}

response = requests.get(
    url="https://api.openweathermap.org/data/2.5/onecall",
    params=parameters,
)
response.raise_for_status()

weather_codes = [
    hour["weather"][0]["id"] for hour in response.json()["hourly"][:12]
]

if any(code < 700 for code in weather_codes):
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today. Take an umbrella with you!",
        from_=os.environ["TWILIO_FROM_NUMBER"],
        to=os.environ["TWILIO_TO_NUMBER"],
    )
    print(message.status)
else:
    print("No rain expected in the next 12 hours.")
