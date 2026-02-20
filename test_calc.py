"""
Файл: test_calc.py
Тест для проверки работы калькулятора (задание 1.3)
"""

import requests
import json

def test_calculator():
    
    url = "http://127.0.0.1:8001/calculate"
    
    # Тестовые данные
    test_cases = [
        {"num1": 5, "num2": 10, "expected": 15},
        {"num1": -3, "num2": 7, "expected": 4},
        {"num1": 2.5, "num2": 3.5, "expected": 6.0},
    ]
    
    print("=" * 50)
    print("ТЕСТИРОВАНИЕ КАЛЬКУЛЯТОРА")
    print("=" * 50)
    
    for i, test in enumerate(test_cases, 1):
        print(f"\nТест {i}: {test['num1']} + {test['num2']} = {test['expected']}")
        
        try:
            response = requests.post(url, json={
                "num1": test["num1"],
                "num2": test["num2"]
            })
            
            print(f"Статус: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"Результат: {result}")
                if result["result"] == test["expected"]:
                    print("УСПЕХ!")
                else:
                    print(f"ОШИБКА: ожидалось {test['expected']}, получено {result['result']}")
            else:
                print(f"ОШИБКА: {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("НЕ УДАЛОСЬ ПОДКЛЮЧИТЬСЯ! Запущен ли сервер?")
            break
        except Exception as e:
            print(f"ОШИБКА: {e}")

if __name__ == "__main__":
    test_calculator()