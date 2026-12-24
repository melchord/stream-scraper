# Stream Scraper

A small Python script that processes Netflix and Prime Video viewing-history exports. It parses viewing dates, separates Netflix show titles into show, season, and episode fields, and prints a preview of the first 10 entries for each selected service.

## Requirements

- Python 3
- A Netflix viewing-history CSV named `NetflixViewingHistory.csv` in the project directory
- A Prime Video viewing-history CSV named `PrimeViewingHistory.csv` in the project directory

## CSV formats

Use the original CSV exports with their header rows intact.

### Netflix

The script reads the `Title` and `Date` columns. Dates are expected in the export's month/day/year format, such as `11/8/26`. Series titles are expected in the form `Show Name: Season: Episode`; the script splits these into show, season, and episode fields. Titles without this format are treated as movies or standalone titles.

```csv
Title,Date
"Show Name: Season 1: Episode Name",11/8/26
"Movie Name",11/8/26
```

### Prime Video

The script reads `Playback Start Datetime (UTC)` and `Title` from the full Prime Video export; the other export columns are ignored. The playback start value should be an ISO 8601 UTC timestamp, for example `2026-11-07T21:12:15Z`. The script uses it as the viewing date and removes surrounding quote characters from titles when present.

## Run

From PowerShell in the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

By default, the script loads and previews both services. Use `--service` to load only one:

```powershell
.\.venv\Scripts\python.exe main.py --service netflix
.\.venv\Scripts\python.exe main.py --service prime
.\.venv\Scripts\python.exe main.py --service both
```

Netflix previews include parsed dates, show or movie titles, season and episode (when available), and whether each entry is a series. Prime Video previews include the playback start date and title.