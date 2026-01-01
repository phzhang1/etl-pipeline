
# Define reference data
flights = [
    {"flight_id": "PA101", "origin": "JFK", "destination": "LHR", "duration_min": 420},
    {"flight_id": "PA102", "origin": "LAX", "destination": "NRT", "duration_min": 660},
    {"flight_id": "PA103", "origin": "SFO", "destination": "SYD", "duration_min": 870},
    {"flight_id": "PA104", "origin": "ORD", "destination": "CDG", "duration_min": 480},
    {"flight_id": "PA105", "origin": "MIA", "destination": "GRU", "duration_min": 540}
]

movies = [
    {"content_id": "M001", "title": "John Wick", "genre": "Action", "duration_min": 120},
    {"content_id": "M002", "title": "Inception", "genre": "Sci-Fi", "duration_min": 148},
    {"content_id": "M003", "title": "The Notebook", "genre": "Romance", "duration_min": 123},
    {"content_id": "M004", "title": "Avengers", "genre": "Action", "duration_min": 143},
    {"content_id": "M005", "title": "Parasite", "genre": "Thriller", "duration_min": 132},
    {"content_id": "M006", "title": "Toy Story", "genre": "Animation", "duration_min": 81},
    {"content_id": "M007", "title": "Interstellar", "genre": "Sci-Fi", "duration_min": 169},
    {"content_id": "M008", "title": "The Godfather", "genre": "Drama", "duration_min": 175},
    {"content_id": "M009", "title": "Finding Nemo", "genre": "Animation", "duration_min": 100},
    {"content_id": "M010", "title": "Mad Max", "genre": "Action", "duration_min": 120}
]


seats = []

for row in range(1, 11): 
    for col in ['A', 'B', 'C', 'D', 'E']:
        seat_id = f"{row}{col}"
        class_type = "Business" if row <= 2 else "Economy"
        seats.append({"seat_id" : seat_id, "class_type" : class_type})