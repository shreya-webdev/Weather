"""
A Python weather dashboard using the Open-Meteo API.
No API key required.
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
    dashboard = WeatherDashboard(Weather(), Geocoder())
    city = input("Enter a city or state name: ").strip()
    dashboard.show_stats(city)
