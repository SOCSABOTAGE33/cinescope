from restful_b.constants import BASE_URL, HEADERS
import requests
import pytest






def test_create_booking(auth_session):
        booking_data = {
            "firstname": "Ryan",
            "lastname": "Gosling",
            "totalprice": 15000,
            "depositpaid": True,
            "bookingdates": {

                "checkin": "2026-06-09",
                "checkout": "2026-06-19",
            },
            "additionalneeds": "Piano"
        }

        create_booking = auth_session.post(f"{BASE_URL}/booking", json=booking_data)
        assert create_booking.status_code == 200, "Ошибка при создании брони"

        booking_id = create_booking.json()["bookingid"]
        assert booking_id is not None, "Идентификатор брони не найден в ответе"
        assert create_booking.json()["booking"]["firstname"] == "Ryan", "Заданное имя не совпадает"
        assert create_booking.json()["booking"]["totalprice"] == 15000, "Заданная стоимость не совпадает"

        get_booking = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_booking.status_code == 200, "бронь не найдена"
        assert get_booking.json()["lastname"] == "Gosling", "Заданная фамилия не совпадает"

        deleted_booking = auth_session.delete(f"{BASE_URL}/booking/{booking_id}")
        assert deleted_booking.status_code == 201, "Не удалось удалить бронирование"

        get_booking = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_booking.status_code == 404, "Бронь не удалилась"

        print("Успешно созданная бронь", create_booking.text)