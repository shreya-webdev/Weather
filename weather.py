"""
README.md Attached
## Weather Dashboard (Python)

A simple Python weather dashboard that utilizes live weather data from the public REST Open-Meteo API.
Just enter the city or state name to get the weather statistics, no API is required.

## Features
* Fetches weather data for any global location using the Open-Meteo Geocoding API.

* Displays temperature, wind speed, and timestamp of current conditions.

* Uses object-oriented programming principles for modularity and clarity.

* Includes robust error handling for failed requests or invalid inputs.

* Requires no API key or authentication.

## Requirements
* Python 3.8 or higher
* requests library (install through pip install requests)

## Usage
Run the script in a terminal:
python weather_dashboard.py

Enter a city or state name when prompted:
Python Weather Dashboard!
Enter a city or state name: 

Sample Output:
Weather Statistics in Chicago
Temperature: 8.7°C
Wind Speed: 9.8 km/h
Time: 2025-10-20T14:45

## Key Concepts Demonstrated
* REST API integration (Geocoding and Forecast APIs)

* JSON parsing and structured data handling

* Exception management and input validation

* Object-oriented programming in Python

* Readable, production-quality code style

## Contact
Shreya Patel - shreyapateltech@gmail.com
"""

import requests

class Weather:
    """Fetches current weather data using Open-Meteo API"""

    URL = "https://api.open-meteo.com/v1/forecast"

    def get_weather(self, latitude: float, longitude: float):
        """Return temperature and data"""
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current_weather": True
        }
        response = requests.get(self.URL, params=params)
        response.raise_for_status()
        data = response.json()
        weather = data.get("current_weather", {})
        return {
            "temperature": weather.get("temperature"),
            "windspeed": weather.get("windspeed"),
            "time": weather.get("time")
        }

class Geocoder:
    """Retrieves latitude and longitude from city name"""
    URL = "https://geocoding-api.open-meteo.com/v1/search"

    def get_coords(self, location: str):
        params = {"name": location, "count": 1}
        response = requests.get(self.URL, params=params, timeout=5)
        response.raise_for_status()
        results = response.json().get("results")
        if not results:
            return None
        place = results[0]
        return place["latitude"], place["longitude"], place["name"], place["country"]


class WeatherDashboard:
    """Displays weather information"""

    def __init__(self, client: Weather, geocoder: Geocoder):
        self.client = client
        self.geocoder = geocoder

    def show_stats(self, city: str):
        """Display weather stats"""
        geodata = self.geocoder.get_coords(city)
        if not geodata:
            print("No location found, please try again")
            return

        lat, lon, name, country = geodata
        weather = self.client.get_weather(lat, lon)
        print(f"Weather Statistics in {city.title()}")
        print(f"Temperature: {weather['temperature']}°C")
        print(f"Wind Speed: {weather['windspeed']} km/h")
        print(f"Time: {weather['time']}")


if __name__ == "__main__":
    print("Python Weather Dashboard!")
    dashboard = WeatherDashboard(Weather(), Geocoder())
    city = input("Enter a city or state name: ").strip()
    dashboard.show_stats(city)
