import json
import os

FILE_NAME = "bookings.txt"


def load_bookings():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_bookings(bookings):
    with open(FILE_NAME, "w") as file:
        json.dump(bookings, file, indent=4)


def book_slot(bookings, booking_id, name, vehicle, service, paid):
    booking = {
        "id": booking_id,
        "name": name,
        "vehicle": vehicle,
        "service": service,
        "paid": paid,
        "status": "BOOKED"
    }

    bookings.append(booking)
    save_bookings(bookings)
    return booking


def cancel(b, hrs):
    if b["status"] != "BOOKED":
        return "Invalid"

    if hrs >= 24:
        rate = 1.0
    elif hrs >= 6:
        rate = 0.5
    else:
        rate = 0.0

    b["status"] = "CANCELLED"
    refund = b["paid"] * rate

    return refund


def find_booking(bookings, booking_id):
    for booking in bookings:
        if booking["id"] == booking_id:
            return booking

    return None