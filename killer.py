import json
import sys
import urllib.parse
import urllib.request
from tkinter import Tk, Entry, Button, Label, StringVar, END


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App")
        self.root.geometry("420x260")
        self.root.resizable(False, False)

        self.city_var = StringVar()
        self.result_var = StringVar(value="Enter a city to check the weather.")

        Label(root, text="Weather App", font=("Segoe UI", 18, "bold")).pack(pady=(16, 8))

        frame = Entry(root, textvariable=self.city_var, width=30, font=("Segoe UI", 12))
        frame.pack(pady=6)
        frame.focus_set()

        Button(root, text="Get Weather", command=self.fetch_weather, width=18, font=("Segoe UI", 11)).pack(pady=8)

        Label(root, textvariable=self.result_var, font=("Segoe UI", 11), wraplength=360, justify="center").pack(pady=12)

    def fetch_weather(self):
        city = self.city_var.get().strip()
        if not city:
            self.result_var.set("Please enter a city name.")
            return

        try:
            weather_data = get_weather(city)
            temperature = weather_data["temp_C"]
            description = weather_data["weatherDesc"]
            humidity = weather_data["humidity"]
            wind = weather_data["windspeedKmph"]
            self.result_var.set(
                f"{city.title()}\n"
                f"Temperature: {temperature}°C\n"
                f"Condition: {description}\n"
                f"Humidity: {humidity}%\n"
                f"Wind: {wind} km/h"
            )
        except Exception as exc:
            self.result_var.set(f"Could not fetch weather.\n{exc}")


def get_weather(city):
    encoded_city = urllib.parse.quote(city)
    url = f"https://wttr.in/{encoded_city}?format=j1"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=10) as response:
        payload = json.load(response)

    current = payload["current_condition"][0]
    return {
        "temp_C": current.get("temp_C", "N/A"),
        "weatherDesc": current.get("weatherDesc", [{}])[0].get("value", "Unknown"),
        "humidity": current.get("humidity", "N/A"),
        "windspeedKmph": current.get("windspeedKmph", "N/A"),
    }


def main():
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
        try:
            data = get_weather(city)
            print(f"Weather for {city.title()}")
            print(f"Temperature: {data['temp_C']}°C")
            print(f"Condition: {data['weatherDesc']}")
            print(f"Humidity: {data['humidity']}%")
            print(f"Wind: {data['windspeedKmph']} km/h")
        except Exception as exc:
            print(f"Unable to fetch weather: {exc}")
        return

    root = Tk()
    WeatherApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
