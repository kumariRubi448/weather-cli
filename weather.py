import sys

import requests
import argparse
import csv,os
import datetime


def save_weather_report(name, country, temp, wind,filename):
    with open("weather_report.csv",'w') as csvfile:
        new_file = not os.path.exists(filename)
        writer = csv.writer(csvfile)
        if new_file:
            writer.writerow(["Time","City","Country","Temperature","Wind_Speed"])
        writer.writerow(([datetime.datetime.now().isoformat(timespec="seconds"),
                         name, country, temp, wind]))

parser = argparse.ArgumentParser(description="Enter the City")
parser.add_argument("city",help="Enter the City")
args = parser.parse_args()
city = args.city.strip()          # no join
if not city:
    print("Please enter a city name.")
    sys.exit(1)

def get_coordinates(city):
    url="https://geocoding-api.open-meteo.com/v1/search?"
    response=requests.get(url,params={"name":city,"count":1})
    data=response.json().get("results")
    if not data:
        return None
    latitude=data["results"][0]["latitude"]
    longitude=data["results"][0]["longitude"]
    name=data["results"][0]["name"]
    country=data["results"][0]["country"]
    # print("latitude:",latitude)
    # print("longitude:",longitude)

    return latitude,longitude,name,country


def get_weather(latitude,longitude):
    url="https://api.open-meteo.com/v1/forecast?"
    response=requests.get(url,params={"latitude":{latitude},"longitude":{longitude}, "current": "temperature_2m,wind_speed_10m"})
    data=response.json()
    print(data)
    temp=data["current"]["temperature_2m"]
    wind=data["current"]["wind_speed_10m"]
    return temp,wind


try:
    place = get_coordinates(city)
    if place is None:
        print("City not found")
        sys.exit(1)
    latitude,longitude,name,country=place
    temperature,wind=get_weather(latitude,longitude)
    save_weather_report(name, country,temperature,wind,filename="weather_report.csv")
    print("Saved to weather_report.csv")
except requests.exceptions.RequestException as e:
    print(f"Network or API error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"Unexpected error ({type(e).__name__}): {e}")
    sys.exit(1)