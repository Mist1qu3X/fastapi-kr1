"""
Файл: test_user.py
Тест для проверки работы с пользователями (задание 1.4)
"""

import requests

def test_user_app():
    
    url = "http://127.0.0.1:8002"
    
    print("=" * 50)
    print("ТЕСТИРОВАНИЕ USER APP")
    print("=" * 50)
    
    # Тест 1: Проверка корневого маршрута
    print("\n1. Проверка корневого маршрута:")
    try:
        response = requests.get(f"{url}/")
        print(f"Статус: {response.status_code}")
        print(f"Ответ: {response.json()}")
        print("УСПЕХ!" if response.status_code == 200 else "❌ ОШИБКА")
    except Exception as e:
        print(f"НЕ УДАЛОСЬ ПОДКЛЮЧИТЬСЯ: {e}")
    
    # Тест 2: Получение пользователя (ЗАДАНИЕ 1.4)
    print("\n2. Получение пользователя (/users):")
    try:
        response = requests.get(f"{url}/users")
        print(f"Статус: {response.status_code}")
        
        if response.status_code == 200:
            user_data = response.json()
            print(f"Данные пользователя:")
            print(f"  - Имя: {user_data['name']}")
            print(f"  - ID: {user_data['id']}")
            print("ЗАДАНИЕ 1.4 ВЫПОЛНЕНО!")
        else:
            print(f"ОШИБКА: {response.text}")
    except Exception as e:
        print(f"ОШИБКА: {e}")

if __name__ == "__main__":
    test_user_app()