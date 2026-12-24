# Stream Scraper

A small Python script that processes a Netflix viewing-history export. It parses viewing dates, separates show titles into show, season, and episode fields, and prints a preview of the first 10 entries.

## Requirements

- Python 3
- A Netflix viewing-history CSV named `NetflixViewingHistory.csv` in the project directory

## Run

From PowerShell in the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

The script prints the parsed dates, show or movie titles, season and episode (when available), and whether each entry is a series.