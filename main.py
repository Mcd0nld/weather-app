import weather
import geocoding


MAX_WIDTH = 50


def main() -> None:
    """
    Управление приложением.
    
    Returns:
        None.
    """
    print("=" * MAX_WIDTH)
    print(f"{'WEATHER APP':^{MAX_WIDTH}}")
    print("=" * MAX_WIDTH)

    while True:
        city_name = input("Введите название города: ").strip().lower() # str
        if not city_name:
            print("Название города не может быть пустым. Попробуйте снова.")
            continue
        if city_name in ('exit', 'выход'):
            print("До скорых встреч!")
            break

        cities = geocoding.search_cities(city_name) # list
        if cities is None:
            print("Попробуйте снова позже...")
            continue
        if cities:
            selected_city = geocoding.choose_city(cities) # dict
            latitude = selected_city.get('latitude') # float(int)
            longitude = selected_city.get('longitude') 
            city_weather = weather.get_weather(latitude, longitude) # dict
            if city_weather is None:
                print("Повторите попытку позже...")
                continue
            else:
                weather.display_weather(selected_city, city_weather)
        else:
            print("Ошибка! Такого города нет.")

if __name__ == "__main__":
    main()