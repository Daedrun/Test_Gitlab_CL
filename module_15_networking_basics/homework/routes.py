from flask import Flask, request, jsonify

from models import init_db
from services import create_room, get_available_rooms, book_room

app = Flask(__name__)

@app.route('/add-room', methods=['POST'])
def add_room_endpoint():
    data = request.get_json()
    create_room(data)
    return '', 200

@app.route('/room', methods=['GET'])
def get_rooms():
    guests = request.args.get('guestsNum', type=int)

    if guests is None:
        rooms = get_available_rooms(0)  # показать все комнаты
    else:
        rooms = get_available_rooms(guests)

    return jsonify({"rooms": rooms}), 200


@app.route('/booking', methods=['POST'])
def booking():
    data = request.get_json()
    success = book_room(
        room_id=data['roomId'],
        check_in=data['bookingDates']['checkIn'],
        check_out=data['bookingDates']['checkOut']
    )

    if not success:
        return 'Room already booked', 409

    return '', 200

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
