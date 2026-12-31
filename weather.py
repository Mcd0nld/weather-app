import requests # подключаем библиотеки
import api_client

# функция для получения словаря с погодой, принимает координаты
def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m", 
            "relative_humidity_2m", 
            "apparent_temperature", 
            "wind_speed_10m",
        ]
    }
    return api_client.fetch_json(url, params)

# функция для вывода информации
def display_weather(city, weather):
    print("-"*50)
    print(f"{city['name']:^50}")
    print("-"*50)
    current = weather.get('current')
    units = weather.get('current_units')
    print(f"\n{'Температура:':<40}{current['temperature_2m']:>5} {units['temperature_2m']}")
    print(f"{'Ощущается как:':<40}{current['apparent_temperature']:>5} {units['apparent_temperature']}")
    print(f"{'Влажность:':<40}{current['relative_humidity_2m']:>5} {units['relative_humidity_2m']}")
    print(f"{'Скорость ветра:':<40}{current['wind_speed_10m']:>5} {units['wind_speed_10m']}")
    print("-" * 50)


# data.keys() представление ключей
# data.values() представление значений
# data.items() представление пар
# data.get() значение по указанному ключу

