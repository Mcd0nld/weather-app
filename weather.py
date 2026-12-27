import requests # подключаем библиотеку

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
    
    response = requests.get(url, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        return f"Ошибка запроса! Код ошибки: {response.status_code}"

# функция для вывода информации
def display_weather(city, weather):
    print("="*30)
    print(f"{city['name']:^30}")
    print("="*30)
    current = weather.get('current')
    units = weather.get('current_units')
    print(f"\n{'Температура:':<20}{current['temperature_2m']:>5} {units['temperature_2m']}")
    print(f"{'Ощущается как:':<20}{current['apparent_temperature']:>5} {units['apparent_temperature']}")
    print(f"{'Влажность:':<20}{current['relative_humidity_2m']:>5} {units['relative_humidity_2m']}")
    print(f"{'Скорость ветра:':<20}{current['wind_speed_10m']:>5} {units['wind_speed_10m']}")
    print("=" * 30)


# data.keys() представление ключей
# data.values() представление значений
# data.items() представление пар
# data.get() значение по указанному ключу

