
import random

# Define reference data
flights = [
    {"flight_id": "PA101", "origin": "JFK", "destination": "LHR", "duration_min": 420},
    {"flight_id": "PA102", "origin": "LAX", "destination": "NRT", "duration_min": 660},
    {"flight_id": "PA103", "origin": "SFO", "destination": "SYD", "duration_min": 870},
    {"flight_id": "PA104", "origin": "ORD", "destination": "CDG", "duration_min": 480},
    {"flight_id": "PA105", "origin": "MIA", "destination": "GRU", "duration_min": 540}
]

movies = [
    {"movie_id": "M001", "title": "John Wick", "genre": "Action", "duration_min": 120},
    {"movie_id": "M002", "title": "Inception", "genre": "Sci-Fi", "duration_min": 148},
    {"movie_id": "M003", "title": "The Notebook", "genre": "Romance", "duration_min": 123},
    {"movie_id": "M004", "title": "Avengers", "genre": "Action", "duration_min": 143},
    {"movie_id": "M005", "title": "Parasite", "genre": "Thriller", "duration_min": 132},
    {"movie_id": "M006", "title": "Toy Story", "genre": "Animation", "duration_min": 81},
    {"movie_id": "M007", "title": "Interstellar", "genre": "Sci-Fi", "duration_min": 169},
    {"movie_id": "M008", "title": "The Godfather", "genre": "Drama", "duration_min": 175},
    {"movie_id": "M009", "title": "Finding Nemo", "genre": "Animation", "duration_min": 100},
    {"movie_id": "M010", "title": "Mad Max", "genre": "Action", "duration_min": 120}
]

seats = []

for row in range(1, 11): 
    for col in ['A', 'B', 'C', 'D', 'E']:
        seat_id = f"{row}{col}"
        class_type = "Business" if row <= 2 else "Economy"
        seats.append({"seat_id" : seat_id, "class_type" : class_type})

# Generate user data
user_interaction = []
interaction_id = 1

for i in range(500): 
    flight = random.choice(flights)
    seat = random.choice(seats)
    movie = random.choice(movies)

    # Define dynamic variables
    start_time = random.randint(0, flight["duration_min"] // 2) # limit only the first half of flight
    est_end_time = start_time + movie["duration_min"]

    # Constraint: Can't watch past flight landing
    if est_end_time > flight["duration_min"]:
        end_time = flight["duration_min"] # the end time is referred to the latest which is when the flight ends
        status = "Error"
    else:
        end_time = est_end_time
        status = "Finished"

    user_interaction.append({
        "interaction_id" : interaction_id,
        "flight_id" : flight["flight_id"],
        "movie_id" : movie["movie_id"],
        "seat_id" : seat["seat_id"],
        "start_time_min" : start_time,
        "end_time_min" : end_time,
        "status" : status
    })

    interaction_id += 1