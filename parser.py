import requests
import time
import pandas as pd
from bs4 import BeautifulSoup

# динамика ставки ЦБ
key_rate_data = {
    '2022-02-11': {'rate_before': 8.5, 'rate_after': 9.5},
    '2022-02-28': {'rate_before': 9.5, 'rate_after': 20.0},
    '2022-03-18': {'rate_before': 20.0, 'rate_after': 20.0},
    '2022-04-29': {'rate_before': 20.0, 'rate_after': 14.0},
    '2022-06-10': {'rate_before': 14.0, 'rate_after': 9.5},
    '2022-07-22': {'rate_before': 9.5, 'rate_after': 8.0},
    '2022-09-16': {'rate_before': 8.0, 'rate_after': 7.5},
    '2022-10-28': {'rate_before': 7.5, 'rate_after': 7.5},
    '2022-12-16': {'rate_before': 7.5, 'rate_after': 7.5},
    '2023-02-10': {'rate_before': 7.5, 'rate_after': 7.5},
    '2023-03-17': {'rate_before': 7.5, 'rate_after': 7.5},
    '2023-04-28': {'rate_before': 7.5, 'rate_after': 7.5},
    '2023-06-09': {'rate_before': 7.5, 'rate_after': 7.5},
    '2023-07-21': {'rate_before': 7.5, 'rate_after': 8.5},
    '2023-08-15': {'rate_before': 8.5, 'rate_after': 12.0},
    '2023-09-15': {'rate_before': 12.0, 'rate_after': 13.0},
    '2023-10-27': {'rate_before': 13.0, 'rate_after': 15.0},
    '2023-12-15': {'rate_before': 15.0, 'rate_after': 16.0},
    '2024-02-16': {'rate_before': 16.0, 'rate_after': 16.0},
    '2024-03-22': {'rate_before': 16.0, 'rate_after': 16.0},
    '2024-04-26': {'rate_before': 16.0, 'rate_after': 16.0},
    '2024-06-07': {'rate_before': 16.0, 'rate_after': 16.0},
    '2024-07-26': {'rate_before': 16.0, 'rate_after': 18.0},
    '2024-09-13': {'rate_before': 18.0, 'rate_after': 19.0},
    '2024-10-25': {'rate_before': 19.0, 'rate_after': 21.0},
    '2024-12-20': {'rate_before': 21.0, 'rate_after': 21.0},
}

# список дат пресс-релизов
sd_dates = pd.to_datetime(list(key_rate_data.keys()))

press_links = {
    '2022-02-11': 'https://cbr.ru/press/PR/?file=11022022_133000Key.htm',
    '2022-02-28': 'https://cbr.ru/press/pr/?file=28022022_094500Key.htm',
    '2022-03-18': 'https://cbr.ru/press/pr/?file=18032022_133000key.htm',
    '2022-04-29': 'https://cbr.ru/press/PR/?file=29042022_133000Key.htm',
    '2022-06-10': 'https://cbr.ru/press/pr/?file=10062022_133000Key.htm',
    '2022-07-22': 'https://cbr.ru/press/pr/?file=22072022_133000Key.htm',
    '2022-09-16': 'https://cbr.ru/press/pr/?file=16092022_133000Key.htm',
    '2022-10-28': 'https://cbr.ru/press/pr/?file=28102022_133000Key.htm',
    '2022-12-16': 'https://cbr.ru/press/pr/?file=16122022_133000Key.htm',
    '2023-02-10': 'https://cbr.ru/press/pr/?file=10022023_133000Key.htm',
    '2023-03-17': 'https://cbr.ru/press/pr/?file=17032023_133000Key.htm',
    '2023-04-28': 'https://cbr.ru/press/pr/?file=28042023_133000Key.htm',
    '2023-06-09': 'https://cbr.ru/press/pr/?file=09062023_133024Key.htm',
    '2023-07-21': 'https://cbr.ru/press/pr/?file=21072023_133000Key.htm',
    '2023-08-15': 'https://cbr.ru/press/pr/?file=15082023_103000Key.htm',
    '2023-09-15': 'https://cbr.ru/press/pr/?file=15092023_133000Key.htm',
    '2023-10-27': 'https://cbr.ru/press/pr/?file=27102023_133000key.htm',
    '2023-12-15': 'https://cbr.ru/press/pr/?file=15122023_133000key.htm',
    '2024-02-16': 'https://cbr.ru/press/pr/?file=16022024_133000key.htm',
    '2024-03-22': 'https://cbr.ru/press/pr/?file=22032024_133000key.htm',
    '2024-04-26': 'https://cbr.ru/press/pr/?file=26042024_133000key.htm',
    '2024-06-07': 'https://cbr.ru/press/pr/?file=07062024_133000Key.htm',
    '2024-07-26': 'https://cbr.ru/press/pr/?file=26072024_133000Key.htm',
    '2024-09-13': 'https://cbr.ru/press/pr/?file=13092024_133000Key.htm',
    '2024-10-25': 'https://cbr.ru/press/pr/?file=25102024_133000Key.htm',
    '2024-12-20': 'https://cbr.ru/press/pr/?file=20122024_133000key.htm',
}

def extract_htm_text(url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7'
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'

        soup = BeautifulSoup(response.text, 'html.parser')
        body = soup.find('body')

        if body:
            # чистим
            for tag in body(['script', 'style', 'img', 'iframe', 'button', 'input', 'link']):
                tag.decompose()

            text = body.get_text(separator=' ', strip=True)

            # убираем пробелы
            text = ' '.join(text.split())

            return text if len(text) > 100 else ''

        return ''

    except Exception as e:
        print(f"Ошибка при извлечении текста с {url}: {e}")
        return ''

cb_press_releases = []

for date_str in sorted(press_links.keys()):
    url = press_links[date_str]

    print(f"{date_str}: ", end='')

    text = extract_htm_text(url)

    if text and len(text) > 100:
        cb_press_releases.append({
            'meeting_date': pd.to_datetime(date_str).date(),
            'release_text': text,
            'n_words': len(text.split()),
            'url': url
        })
        print(f"{len(text.split())} слов")
    else:
        cb_press_releases.append({
            'meeting_date': pd.to_datetime(date_str).date(),
            'release_text': '',
            'n_words': 0,
            'url': url
        })
        print(f"ошибка")

    time.sleep(0.5)

cb_releases_df = pd.DataFrame(cb_press_releases)

# Статистика по годам
# cb_releases_df['year'] = pd.to_datetime(cb_releases_df['meeting_date']).dt.year

for i, row in cb_releases_df[cb_releases_df['n_words'] > 0].head(3).iterrows():
    print(f"\n{row['meeting_date']}:")
    print(f"  {row['release_text'][:300]}...")

cb_releases_df.to_csv('cb_press_releases.csv', index=False, encoding='utf-8-sig')
