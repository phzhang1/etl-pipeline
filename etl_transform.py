import os 
import pandas as pd

# Create output directory
os.makedirs('data/processed', exist_ok=True)

# Load Data
user_interactions = pd.read_csv('data/raw/user_interactions.csv')
system_logs = pd.read_csv('data/raw/system_logs.csv')

# Join Data
merged_df = user_interactions.merge(
    system_logs,
    on=['flight_id','seat_id'],
    how=['left'],
    suffixes=('', '_log')
)

# Filtering to keep clean rows and errors within 5 minutes for realistic relation to the interaction
def is_within_time_window(row):

    if pd.isna(row['timestamp_min']):
        return True # Keep rows with no errors
    time_diff = abs(row['end_time_min'] - row['timestamp_min'])
    return time_diff <= 5 # Keep errors that are close to interaction end

# Apply the function to every row and create new subset dataframe for all kept values
merged_df['within_window'] = merged_df.apply(is_within_time_window, axis=1)
merged_df = merged_df.loc[merged_df['within_window']].copy()

# Calculate time difference (NaN for rows without errors)
merged_df['time_diff'] = abs(merged_df['end_time_min'] - merged_df['timestamp_min']) 

# Sort by first, NaN will default to last
merged_df = merged_df.sort_values('time_diff')

# Keep only the closest matching error for each interaction
merged_df = merged_df.groupby('interaction_id').first().reset_index()
