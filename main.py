import pandas as pd

# Load the official export for Netflix
df = pd.read_csv('NetflixViewingHistory.csv')

# Clean dates
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Netflix structures TV entries as "Show Title: Season X: Episode Title"
# Split the 'Title' into components
split_titles = df['Title'].str.split(':', n=2, expand=True)

df['Show_or_Movie'] = split_titles[0].str.strip()
df['Season'] = split_titles[1].str.strip() if 1 in split_titles.columns else None
df['Episode'] = split_titles[2].str.strip() if 2 in split_titles.columns else None
df['Is_Series'] = df['Season'].notnull()

# Sort chronologically

# Preview 
print(df[['Date', 'Show_or_Movie', 'Season', 'Episode', 'Is_Series']].head(10))