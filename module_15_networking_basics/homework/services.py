from models import (
    add_room,
    get_all_rooms,
    get_booked_room_ids,
    add_booking
)


def create_room(data: dict):
    add_room(
        floor=data['floor'],
        beds=data['beds'],
        guest_num=data['guestNum'],
        price=data['price']
    )


def get_available_rooms(guests_num: int):
    rooms = get_all_rooms()
    booked_ids = get_booked_room_ids()

    result = []
    for room in rooms:
        room_id, floor, beds, guest_num, price = room

        if room_id in booked_ids:
            continue

        if guest_num >= guests_num:
            result.append({
                "roomId": room_id,
                "floor": floor,
                "guestNum": guest_num,
                "beds": beds,
                "price": price
            })

    return result


def book_room(room_id: int, check_in: int, check_out: int) -> bool:
    booked_ids = get_booked_room_ids()

    if room_id in booked_ids:
        return False  # already booked

    add_booking(room_id, check_in, check_out)
    return True
