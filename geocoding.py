import api_client


GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
NUMBER_OF_RESULTS = 5


def search_cities(city_name: str) -> list[dict] | None:
    """
    Выполняет поиск городов.

    Args:
        city_name: Название города для поиска.
    
    Returns:
        Список словарей (каждый словарь это город с одинаковым названием) или None.
    """
    params = {
        "name": city_name,
        "count": NUMBER_OF_RESULTS,
        "language": "ru",
        "format": "json"
    }
    data = api_client.fetch_json(GEO_URL, params)
    if data is None:
        return None
    else:
        return data.get('results', [])


def choose_city(cities: list[dict]) -> dict:
    """
    Представляет список городов на выбор и возвращает выбранный город.

    Args:
        cities: Список словарей (городов).
    
    Returns:
        Словарь выбранного города.
    """
    # если один город автоматически возвращаем его
    if len(cities) == 1:
        return cities[0]
    for index, city in enumerate(cities, start=1):
        print(f"{index}. {city.get('name', 'Нет данных')}, {city.get('country', 'Нет данных')}, {city.get('admin1', 'Нет данных')}")
    while True:
        try:
            choice = int(input("Введите номер города: "))
            if 1 <= choice <= len(cities):
                return cities[choice - 1]
            else:
                print("Неверный диапазон. Попробуйте снова.")
        except ValueError:
            print("Ошибка! Введите целое число.")

