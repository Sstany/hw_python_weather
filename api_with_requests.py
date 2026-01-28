import requests
import sys

def fetch_posts_with_requests(limit=5, timeout=5):
    url = "https://jsonplaceholder.typicode.com/posts"
    
    try:
        response = requests.get(url, timeout=timeout)
        
        response.raise_for_status()
        posts = response.json()
        
        for i, post in enumerate(posts[:limit], 1):
            print(f"\n{'='*50}")
            print(f"ПОСТ #{i}")
            print(f"Заголовок: {post.get('title', 'Нет заголовка')}")
            print(f"Тело: {post.get('body', 'Нет содержимого')}")
        
        return True
        
    except requests.exceptions.Timeout:
        print(f"Ошибка: Превышено время ожидания ({timeout} секунд)")
    except requests.exceptions.ConnectionError:
        print("Ошибка соединения: Проверьте интернет-подключение")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при выполнении запроса: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {type(e).__name__}: {e}")
    
    return False

if __name__ == "__main__":
    print("=" * 50)
    print("Получение данных из JSONPlaceholder API")
    
    fetch_posts_with_requests(limit=5, timeout=10)
    
    print("=" * 50)