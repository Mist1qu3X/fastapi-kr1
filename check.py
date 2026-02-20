# check.py
import requests

response = requests.post(
    "http://127.0.0.1:8002/test",
    json={"name": "тест", "value": 5}
)
print(response.json())