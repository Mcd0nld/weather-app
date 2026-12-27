import weather
import geocoding

# функция для управление приложением
def main():
    while True:
        city_name = input("Введите город: ").strip() # str
        if not city_name:
            print("Название города не может быть пустым. Попробуйте снова.")
            continue
        break

    cities = geocoding.search_cities(city_name) # list
    if cities is None:
        return "Попробуйте снова позже."
    if cities:
        selected_city = geocoding.choose_city(cities) # dict
        latitude = selected_city.get('latitude') # float(int)
        longitude = selected_city.get('longitude') 
        city_weather = weather.get_weather(latitude, longitude) # dict
        # не совсем понимаю как проверить результат выполнения get_weather
        weather.display_weather(selected_city, city_weather)
    else:
        print("Ошибка! Такого города нет.")

if __name__ == "__main__":
    main()