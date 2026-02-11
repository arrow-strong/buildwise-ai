def generate_blueprint(area, floors):
    floor_area = area  # area per floor

    # Room distribution percentage
    room_distribution = {
        "Living Room": 0.25,
        "Master Bedroom": 0.20,
        "Bedroom 2": 0.18,
        "Kitchen": 0.12,
        "Bathrooms": 0.10,
        "Dining Area": 0.10,
        "Balcony": 0.05
    }

    rooms = {}

    for room, percentage in room_distribution.items():
        room_area = int(floor_area * percentage)

        # Assume rectangular shape for simple dimension estimation
        length = round((room_area ** 0.5) * 1.2, 2)
        width = round(room_area / length, 2)

        rooms[room] = {
            "area_sq_yards": room_area,
            "length_yards": length,
            "width_yards": width
        }

    return {
        "floors": floors,
        "area_per_floor": floor_area,
        "rooms_per_floor": rooms
    }
