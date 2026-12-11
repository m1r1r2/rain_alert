import requests
from twilio.rest import Client
import os


api_key = os.environ["TWILIO_API_KEY"]
account_sid =os.environ["TWILIO_ACCOUNT_SID"]
api_secret = os.environ["TWILIO_API_SECRET"]

parameter ={
    "lat":"19.075983",
    "lon":"72.877655",
    "appid":"5ff4c25b9158133320a531398b7b90e0",
    "cnt":4,
}
response =requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameter)
response.raise_for_status()
weather_data = response.json()
will_rain = False
for data in weather_data["list"]:
     weather_code = data["weather"][0]["id"]
     if int(weather_code) <900:
         will_rain = True
if will_rain:
    client = Client(api_key, api_secret, account_sid)

    message = client.messages.create(
        body="sms_internal_alerts",
        from_="+17372508034",
        to="+919372682614",
    )

    print("Message SID:", message.sid)
    print("Message Status:", message.status)

# print(temp)

