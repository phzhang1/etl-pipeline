# Progress Log

This progress log captures the reasoning, design decision, and intent behind each stage of development, organized by the days they were completed.
## Design Overview

### Extracting the Data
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

Next, we can adapt the generation with errors. 
- Use a 10% probability of system failure
- Set up error for 5 minutes before movie ended
- Ensure it's after start time
- Create the log
    - Include error type and severity 
- Replace user interaction end time with error_time and status with "Quit_Error"

Lastly, we set up the csv files for clean vs unclean data and create the folder to store them 

### Transforming and Loading the Data
After extracting the data, we can use pandas left join to merge the two CSV files:
- Join based on `flight_id` and `seat_id` 
- Filter rows to keep either:
    - Interactions with no errors (`NaN` timestamp)
        - Keeping `NaN` for interactions with no errors prevents selecting "zero-error" rows when determining the closest error
    - Errors occuring within 5 minutes of interaction end time
- Compute the time difference where the closest error to interaction comes first
- Group by `interaction_id` and keep the first row as closest for one to one mapping between interaction and error.
- Export to csv for ready to load use

## 01-01-2026
- Defined static references for ETL pipeline:
    - Flights: `flight_id`, `origin`, `destination`, `duration`
    - Movies: `movie_id`, `title`, `genre`, `duration`
    - Seats: `seat_id`, `class_type` (Business/Economy)
- Seats generated programmatically for rows 1-10 and columns A-E
- Defined dynamic variables and loop for generating passenger interactions
    - Assigned random flight, seat, and movie for each passenger
    - Generated random start time limited to first half of flight
    - Calculated estimated end time based on movie duration
    - Applied constraint: end time can't exceed flight duration
    - Set `status` to "Finished" or "Error" based on constraint
- Defined loop for error data input. 
    - Used a 10% probability for occurrence
    - Error timestamp set 5 minutes before movie ended 
    - Logged error type and severity 
    - Updated user interaction and status 
- Created `data/raw/` folder to store output
- Exported `user_interactions.csv` and `system_logs.csv` to separate clean vs unclean data.

## 01-02-2026
- Implemented ETL transform step using pandas
    - Joined `user_interactions` and `system_logs` on `flight_id` and `seat_id`
    - Applied time-window filtering to keep errors within 5 minutes of interaction end
    - Preserved `NaN` timestamps for clean interactions to avoid false error selection
    - Resolved multiple-error cases by selecting the closest log per interaction
- Exported finalized dataset to `data/processed` for downstream loading



