import requests # подключаем библиотеку

url = "https://api.open-meteo.com/v1/forecast?latitude=48.2082&longitude=16.3738&current=temperature_2m"

response = requests.get(url) # выполняем http-запрос методом get

print(response)
print(type(response))
print(response.status_code)
print(type(response.status_code)) # int
print(response.text)
print(type(response.text))
print(type(response.json())) # получили словарь, 
print(type(response.json)) # получили метод, не совсем понимаю причину

data = response.json() # преобразуем исходный json в словарь
# получаем температуру и единицу измерения

if response.status_code == 200:
    print(f"Текущая температура в Вене: {data["current"]["temperature_2m"], data["current_units"]["temperature_2m"]}")
else:
    print("Ошибка!")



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
