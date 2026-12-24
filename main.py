import argparse

import pandas as pd


def load_netflix_history():
    df = pd.read_csv('NetflixViewingHistory.csv')

    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    split_titles = df['Title'].str.split(':', n=2, expand=True)

    df['Show_or_Movie'] = split_titles[0].str.strip()
    df['Season'] = split_titles[1].str.strip() if 1 in split_titles.columns else None
    df['Episode'] = split_titles[2].str.strip() if 2 in split_titles.columns else None
    df['Is_Series'] = df['Season'].notnull()

    return df


def load_prime_history():
    df = pd.read_csv('PrimeViewingHistory.csv')
    df['Date'] = pd.to_datetime(
        df['Playback Start Datetime (UTC)'], errors='coerce', utc=True
    )
    df['Title'] = df['Title'].str.strip('"')

    return df[['Date', 'Title']]


def main():
    parser = argparse.ArgumentParser(description='Load streaming viewing history.')
    parser.add_argument(
        '--service',
        choices=('netflix', 'prime', 'both'),
        default='both',
        help='which viewing history to load (default: both)',
    )
    service = parser.parse_args().service

    if service in ('netflix', 'both'):
        df = load_netflix_history()
        print('Netflix viewing history:')
        print(df[['Date', 'Show_or_Movie', 'Season', 'Episode', 'Is_Series']].head(10))

    if service in ('prime', 'both'):
        df = load_prime_history()
        print('Prime viewing history:')
        print(df.head(10))


if __name__ == '__main__':
    main()