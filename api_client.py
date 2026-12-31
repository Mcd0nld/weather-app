import requests

# выполнение http-запросов и обработка ошибок
def fetch_json(url, params):
    try:
        response = requests.get(url, params=params, timeout=(3,10))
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