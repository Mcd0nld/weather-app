import api_client


WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
MAX_WIDTH = 50


def get_weather(latitude: int | float, longitude: int | float) -> dict | None:
    """
    Выполняет запрос погоды по выбранным координатам.

    Args:
        latitude: Широта (от -90 до 90).
        longitude: Долгота (от -180 до 180).
    
    Returns:
        Словарь с погодой или None.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m", 
            "relative_humidity_2m", 
            "apparent_temperature", 
            "wind_speed_10m",
        ],
        "wind_speed_unit": "ms",
    }
    return api_client.fetch_json(WEATHER_URL, params)


def display_weather(city: dict, weather: dict) -> None:
    """
    Выводит информацию о погоде выбранного города.

    Args:
        city: Словарь выбранного города.
        weather: Словарь погоды выбранного города.
    
    Returns:
        None.
    """
    print("-" * MAX_WIDTH)
    print(f"{city['name']:^{MAX_WIDTH}}")
    print("-" * MAX_WIDTH)
    current = weather.get('current')
    units = weather.get('current_units')

    # перевод показателей для удобного вывода
    indicators = {
        'temperature_2m': 'Температура',
        'apparent_temperature': 'Ощущается как',
        'relative_humidity_2m': 'Влажность',
        'wind_speed_10m': 'Скорость ветра',
    }

    # вывод всех показателей
    for item in indicators.items():
        print(f"{item[1]:<40}{current[item[0]]:>5} {units[item[0]]}")

    print("-" * MAX_WIDTH)


# data.keys() представление ключей
# data.values() представление значений
# data.items() представление пар
# data.get() значение по указанному ключу

