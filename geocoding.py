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
    # тут наверное можно сделать функцию для обработки исключений
    # точно не знаю как предпологаю что ее можно отдельно гдето разместить для проверки любых запросов на ошибки
    try:
        geo_response = requests.get(geo_url, params=params, timeout=(3,10))
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        return geo_data.get('results', [])
    # превышение времени ожидания
    except requests.exceptions.Timeout:
        print("Превышено время ожидания ответа.")
        return None
    # ошибка подключения
    except requests.exceptions.ConnectionError:
        print("Не удалось подключиться к серверу.")
        return None
    # http ошибка сервера
    except requests.exceptions.HTTPError:
        print("Сервер вернул ошибку.")
        return None
    # ошибка преобразования json
    except requests.exceptions.JSONDecodeError:
        print("Не удалось обработать ответ сервера")
        return None

# функция для получения словаря выбранного города, получает список городов
def choose_city(cities):
    # если один город автоматически возвращаем его
    if len(cities) == 1:
        return cities[0]
    for index, city in enumerate(cities, start=1):
        print(f"{index}. {city['name']}, {city['country']}, {city.get('admin1', 'Нет данных')}")
    while True:
        try:
            choice = int(input("Введите номер города: "))
            if 1 <= choice <= len(cities):
                return cities[choice - 1]
            else:
                print("Неверный диапазон. Попробуйте снова.")
        except ValueError:
            print("Ошибка! Введите целое число.")

