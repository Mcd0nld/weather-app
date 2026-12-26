import requests

city_name = input("Введите город: ").strip()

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
    # проверка чтобы словарь не был пустым
    if geo_data.get('results'):

        for index, city in enumerate(geo_data['results'], start=1):
            print(f"{index}. {city['name']}, {city['country']}")
        
        while True:
            try:
                choice = int(input("Введите номер города: "))
                if 1 <= choice <= len(geo_data['results']):
                    print('Успешно!')
                    break
                else:
                    print("Не верный диапазон. Попробуйте снова.")
            except ValueError:
                print("Ошибка! Введите целое число.")
            
        selected_city = geo_data['results'][choice - 1]
        print("\nВы выбрали:")
        print(f"Город: {selected_city.get('name')}")
        print(f"Страна: {selected_city.get('country')}")
        print(f"Широта: {selected_city.get('latitude')}")
        print(f"Долгота: {selected_city.get('longitude')}")
        print(f"Население: {selected_city.get('population', 'Нет данных')}")
        print(f"Часовой пояс: {selected_city.get('timezone')}")

        # print(geo_response.text)
    else:
        print("Город не найден. Проверьте правильность написания")
else:
    print("Ошибка запроса!")
    print(f"Код ошибки: {geo_response.status_code}")

# широта (latitude) от -90 до 90
# долгота (longitude) от -180 до 180
# geocoding - процесс преобразования названия в координаты