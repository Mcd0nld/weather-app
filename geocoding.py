import requests

city = input("Введите город: ").strip().lower()

url = "https://geocoding-api.open-meteo.com/v1/search"

params = {
    "name": city,
    "count": 5,
    "language": "ru",
    "format": "json"
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()
    # тут хотел проверку сделать, но не выдает пустого cловаря
    if 'results' in data:

        for i, item in enumerate(data['results'], start=1):
            print(f"{i}. {item['name']}, {item['country']}")
        
        while True:
            try:
                num = int(input("Введите цифру города: "))
                if 1 <= num < len(data['results']):
                    print('Успешно!')
                    break
                else:
                    print("Не верный диапазон. Попробуйте снова")
            except ValueError:
                print("Ошибка! Введите цифру")
            
        result = data['results'][num - 1]
        print("\nВы выбрали:")
        print(f"Город: {result.get('name')}")
        print(f"Страна: {result.get('country')}")
        print(f"Широта: {result.get('latitude')}")
        print(f"Долгота: {result.get('longitude')}")
        print(f"Население: {result.get('population')}")
        print(f"Часовой пояс: {result.get('timezone')}")

        # print(response.text)
        # print(data['results'][0]['name'])
        # print(data['results'][0]['country'])
        # print(data['results'][0]['latitude'])
        # print(data['results'][0]['longitude'])
        # print(data['results'][0]['population'])
        # print(data['results'][0]['timezone'])
    else:
        print("Город не найден. Проверьте правильность написания")
else:
    print("Ошибка запроса!")
    print(f"Код ошибки: {response.status_code}")

# широта (latitude) от -90 до 90
# долгота (longitude) от -180 до 180
# geocoding - процесс преобразования названия в координаты