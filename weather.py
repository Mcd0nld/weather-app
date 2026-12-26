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
        print(f"Ошибка запроса! Код ошибки: {response.status_code}")

# функция для вывода информации
def display_weather(city, weather):
    print("="*30)
    print(f"{city['name']:^30}")
    print("="*30)
    current = weather.get('current')
    units = weather.get('current_units')
    # до сих пор не понимаю как ровно сделать форматирование
    print(f"\n{'Температура:':<24}{current['temperature_2m']}{units['temperature_2m']}")
    print(f"{'Ощущается как:':<24}{current['apparent_temperature']}{units['apparent_temperature']}")
    print(f"{'Влажность:':<27}{current['relative_humidity_2m']}{units['relative_humidity_2m']}")
    print(f"{'Скорость ветра:':<23}{current['wind_speed_10m']}{units['wind_speed_10m']}")
    print("=" * 30)

# w = {'latitude': 55.7817, 
#      'longitude': 37.570797, 
#      'generationtime_ms': 0.07081031799316406, 
#      'utc_offset_seconds': 0, 
#      'timezone': 'GMT', 
#      'timezone_abbreviation': 'GMT', 
#      'elevation': 151.0, 
#      'current_units': {'time': 'iso8601', 'interval': 'seconds', 'temperature_2m': '°C', 'relative_humidity_2m': '%', 'apparent_temperature': '°C', 'wind_speed_10m': 'km/h'}, 
#      'current': {'time': '2026-12-25T18:30', 'interval': 900, 'temperature_2m': -3.4, 'relative_humidity_2m': 92, 'apparent_temperature': -7.1, 'wind_speed_10m': 6.3}}
# city = {'id': 524901, 
#         'name': 'Москва', 
#         'latitude': 55.75204, 
#         'longitude': 37.61781, 
#         'elevation': 155.0, 
#         'feature_code': 'PPLC', 
#         'country_code': 'RU', 
#         'admin1_id': 524894, 
#         'timezone': 'Europe/Moscow', 
#         'population': 10381222, 
#         'country_id': 2017370, 
#         'country': 'Россия', 
#         'admin1': 'Москва'}
# weather = get_weather(55.75204, 37.61781)
# print(display_weather(city, weather))

# data.keys() представление ключей
# data.values() представление значений
# data.items() представление пар
# data.get() значение по указанному ключу
