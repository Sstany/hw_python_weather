import requests
import json

def get_weather_openweather(city_name, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric', 
        'lang': 'ru'  
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()  

        data = response.json()
        
        temperature = data['main']['temp']
        description = data['weather'][0]['description']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']
        
        print(f"\n{'='*50}")
        print(f"Погода в городе {city_name}:")
        print(f"Температура: {temperature}°C (ощущается как {feels_like}°C)")
        print(f"Описание: {description.capitalize()}")
        print(f"Влажность: {humidity}%")
        print(f"{'='*50}")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")
        return None
    except KeyError as e:
        print(f"Ошибка при обработке данных: не найден ключ {e}")
        return None

def main():
    print("=" * 50)
    print("ПРОГРАММА ПОЛУЧЕНИЯ ДАННЫХ О ПОГОДЕ")
    print("=" * 50)
    

    api_key = input("\nВведите ваш API ключ OpenWeather: ").strip()
    if api_key:
        city = input("Введите название города: ").strip()
        if city:
            get_weather_openweather(city, api_key)
        else:
            print("Название города не может быть пустым!")

if __name__ == "__main__":
    main()