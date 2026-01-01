# Progress Log

## Context / Notes
Before modeling passenger interaction, need to define static variables for foundation.
- Flight Info: unique id, origin, destination, total flight time
- Movie Entertainment: title, length, genre
- Aircraft Seat Position: class and seat number

Then we can model the passenger interactions by referencing and personalizing separate variables. 
- References to static: flight, seat, and content
- Start Time (mins): When the passenger started watching 
- End Time (mins): When the passenger stopped watching 
- Status: Whether the movie was fully watched or quit. 

### 01-01-2026
- Defined static references for ETL pipeline:
    - Flights: flight_id, origin, destination, duration
    - Movies: content_id, title, genre, duration
    - Seats: seat_id, class_type (Business/Economy)
- Seats generated programmatically for rows 1-10 and columns A-E


