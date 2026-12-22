import requests # подключаем библиотеку

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 48.2082,
    "longitude": 16.3738,
    "current": ["temperature_2m", "relative_humidity_2m", "apparent_temperature", "wind_speed_10m"]
}

response = requests.get(url, params=params) # выполняем http-запрос методом get с параметрами
# проверяем статус до преобразования
if response.status_code == 200:
    data = response.json() # преобразуем исходный json в словарь
    print("============================")
    print("       ПОГОДА В ВЕНЕ        ")
    print("============================\n")
    print(f"Температура:        {data['current']['temperature_2m']}{data['current_units']['temperature_2m']}")
    print(f"Ощущается как:      {data['current']['apparent_temperature']}{data['current_units']['apparent_temperature']}")
    print(f"Влажность:          {data['current']['relative_humidity_2m']}{data['current_units']['relative_humidity_2m']}")
    print(f"Скорость ветра:     {data['current']['wind_speed_10m']}{data['current_units']['wind_speed_10m']}")
    print("\n============================")
    
    print(f"Текущая температура в Вене: {data['current']['temperature_2m']}{data['current_units']['temperature_2m']}")
else:
    print("Ошибка запроса!")
    print(f"Код ошибки: {response.status_code}")
    print(f"Описание: {response.json()['reason']}")


# ?latitude=48.2082&longitude=16.3738&current=temperature_2m
# data = {
#     "latitude":48.19585,
#     "longitude":16.367817,
#     "generationtime_ms":0.03647804260253906,
#     "utc_offset_seconds":0,
#     "timezone":"GMT",
#     "timezone_abbreviation":"GMT",
#     "elevation":179.0,
#     "current_units":{"time":"iso8601","interval":"seconds","temperature_2m":"°C"},
#     "current":{"time":"2026-12-13T20:30","interval":900,"temperature_2m":7.2}
# }

# data.keys() представление ключей
# data.values() представление значений
# data.items() представление пар
# data.get() значение по указанному ключу
# широта (latitude) от -90 до 90
# долгота (longitude) от -180 до 180
# print(data["current"]["temperature_2m"], data["current_units"]["temperature_2m"])
