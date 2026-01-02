import os 
import pandas as pd

# Create output directory
os.makedirs('data/processed', exist_ok=True)

# Load Data
user_interactions = pd.read_csv('data/raw/user_interactions.csv')
system_logs = pd.read_csv('data/raw/system_logs.csv')

