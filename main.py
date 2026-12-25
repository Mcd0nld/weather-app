import requests # подключаем библиотеку

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 48.2082,
    "longitude": 16.3738,
    "current": [
        "temperature_2m", 
        "relative_humidity_2m", 
        "apparent_temperature", 
        "wind_speed_10m",
    ]
}

response = requests.get(url, params=params) # выполняем http-запрос методом get с параметрами
# проверяем статус до преобразования
if response.status_code == 200:
    data = response.json() # преобразуем исходный json в словарь
    current = data['current']
    units = data['current_units']
    print("=" * 30)
    print(f"{'ПОГОДА В ВЕНЕ':^30}")
    print("=" * 30)
    # разобраться с форматированием, тк я подогнал но если другие значения может разойтись
    print(f"{'Температура:':<25}{current['temperature_2m']}{units['temperature_2m']}")
    print(f"{'Ощущается как:':<25}{current['apparent_temperature']}{units['apparent_temperature']}")
    print(f"{'Влажность:':<27}{current['relative_humidity_2m']}{units['relative_humidity_2m']}")
    print(f"{'Скорость ветра:':<22}{current['wind_speed_10m']}{units['wind_speed_10m']}")
    print("=" * 30)
    # print(response.url)
    # чтобы поменять на метры в секунду нужен параметр wind_speed_unit=ms
else:
    print("Ошибка запроса!")
    print(f"Код ошибки: {response.status_code}")
    print(f"Описание: {response.json()['reason']}")

# data.keys() представление ключей
# data.values() представление значений
# data.items() представление пар
# data.get() значение по указанному ключу
