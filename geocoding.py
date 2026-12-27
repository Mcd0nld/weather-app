import requests

# функция для поиска города, возвращает список найденных городов
def search_cities(city_name):
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city_name,
        "count": 5,
        "language": "ru",
        "format": "json"
    }
    geo_response = requests.get(geo_url, params=params)
    if geo_response.status_code == 200:
        geo_data = geo_response.json()
        return geo_data.get('results', [])
    else:
        print(f"Ошибка запроса! Код ошибки: {geo_response.status_code}")

# функция для получения словаря выбранного города, получает список городов
def choose_city(cities):
    # если один город автоматически возвращаем его
    if len(cities) == 1:
        return cities[0]
    for index, city in enumerate(cities, start=1):
        print(f"{index}. {city['name']}, {city['country']}, {city['admin1']}")
    while True:
        try:
            choice = int(input("Введите номер города: "))
            if 1 <= choice <= len(cities):
                return cities[choice - 1]
            else:
                print("Неверный диапазон. Попробуйте снова.")
        except ValueError:
            print("Ошибка! Введите целое число.")

