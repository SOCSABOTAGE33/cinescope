import requests


URL = "https://127.0.0.1:8000/api/user"

data = {
    "firstname": "Ilya",
    "lastname": "Savin",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2020-01-04",
        "checkout": "2020-02-04"
    },
    "additionalneeds": "Breakfast"
}
response_post = requests.post(URL, json=data)

assert response_post.status_code == 200

response_post_json = response_post.json()
booking_id = response_post_json["booking_id"]

print(f"Создано бронирование с ID: {booking_id}")

GET_URL = f"{URL}/{booking_id}"

response_get = requests.get(GET_URL, verify=False)

assert response_get.status_code == 200, f"Ошибка при получении бронирования: {response_get.status_code}"

response_get_json = response_get.json()

sent_name = data["firstname"]
received_name = response_get_json["firstname"]

assert received_name == sent_name,  f"Имена не совпадают! Отправляли: {sent_name}, получили: {received_name}"

print("Тест успешно пройден: бронирование создано и проверено через GET!")
