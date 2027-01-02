import requests


REQUEST_TIMEOUT = (3, 10)


def fetch_json(url: str, params: dict) -> dict | None:
    """
    Выполняет запрос и обрабатывает ошибки.

    Args:
        url: Базовый URL адрес веб-приложения.
        params: Параметры поиска.
    
    Returns:
        Словарь ответа или None.
    """
    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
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