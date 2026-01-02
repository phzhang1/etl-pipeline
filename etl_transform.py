'''
In-Flight Entertainment (IFE) Data Pipeline (Transform Phase)

This script performs the 'Transformation' phase of an ETL pipeline.
It ingests the raw CSV files created from the extraction phase and merges them into a unified dataset

Key Transformations:
1. Left Join: retain all user interactions
2. Temporal Matching: matches errors to sessions only if they occurred within a 5-minute window
3. Deduplication: Resolves cases where multiple errors map to one session by prioritizing closest timestamp.
4. Data Cleaning: Imputes missing values for non-error sessions.

Output:
    - data/processed/start_final.csv
'''
import os 
import pandas as pd

# Create output directory
os.makedirs('data/processed', exist_ok=True)

# Load Raw Data
user_interactions = pd.read_csv('data/raw/user_interactions.csv')
system_logs = pd.read_csv('data/raw/system_logs.csv')

# Join Data
merged_df = user_interactions.merge(
    system_logs,
    on=['flight_id','seat_id'],
    how='left',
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

# Cleanup

# Create the error flags
merged_df['has_error'] = merged_df['log_id'].notna()

# Fill in missing error codes
merged_df['error_code'] = merged_df['error_code'].fillna('No Error')
merged_df['severity'] = merged_df['severity'].fillna('None')

# Select and order final columns
final_columns = [
    'interaction_id',
    'flight_id',
    'seat_id',
    'movie_id',
    'start_time_min',
    'end_time_min',
    'status',
    'has_error',
    'error_code',
    'severity',
    'timestamp_min'
]

final_df = merged_df[final_columns].copy()

# Export the data
output_path = 'data/processed/start_final.csv'
final_df.to_csv(output_path, index=False)