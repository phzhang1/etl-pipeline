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

After setting everything up, we can now generate random passenger interactions.
1. Assign random for each static variable
2. Create random dynamic start time to account for only first half of flight 
3. Calculate the estimated end time for constraint
4. Set up constraint to determine actual end time: if end time > flight duration = not able to finish
5. Apply the interactions to each passenger
### 01-01-2026
- Defined static references for ETL pipeline:
    - Flights: flight_id, origin, destination, duration
    - Movies: content_id, title, genre, duration
    - Seats: seat_id, class_type (Business/Economy)
- Seats generated programmatically for rows 1-10 and columns A-E
- Defined dynamic variables and loop for generating passenger interactions
    - Assigned random flight, seat, and movie for each passenger
    - Generated random start time limited to first half of flight
    - Calculated estimated end time based on movie duration
    - Applied constraint: end time can't exceed flight duration
    - Set status to "Finished" or "Error" based on constraint


