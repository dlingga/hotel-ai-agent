def check_late_checkout_availability(booking_id: str) -> dict:
    return {
        "booking_id": booking_id,
        "available": True,
        "max_extra_hours": 2
    }


def calculate_late_checkout_fee(hours: int) -> dict:
    fee_per_hour = 20
    total_fee = fee_per_hour * hours

    return {
        "hours": hours,
        "fee_per_hour": fee_per_hour,
        "total_fee": total_fee
    }


def check_stay_extension_availability(booking_id: str, additional_nights: int) -> dict:
    return {
        "booking_id": booking_id,
        "available": True,
        "additional_nights": additional_nights,
        "room_type": "Deluxe Room"
    }


def get_breakfast_offer(hotel_id: str) -> dict:
    return {
        "available": True,
        "price_per_person": 18,
        "details": "Breakfast buffet is available from 6:30 AM to 10:30 AM."
    }


def get_upgrade_options(booking_id: str) -> dict:
    return {
        "available": True,
        "options": [
            {"room_type": "Premier Room", "price_delta": 40},
            {"room_type": "Junior Suite", "price_delta": 90},
        ]
    }