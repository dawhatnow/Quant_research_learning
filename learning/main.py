import pandas as pd
# StrinfIO is used to read the html table into a pandas dataframe
from io import StringIO
import requests
from bs4 import BeautifulSoup


def get_sp500_companies():
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    res = requests.get("https://en.wikipedia.org/wiki/List_of_S%26P_500_companies", headers=headers)
    # now we will parse the content of the request with BeautifulSoup
    soup = BeautifulSoup(res.content, 'html.parser')

    tables = soup.find_all('table')  # we want the first table
    if not tables:
        print("Error: No tables found on the page")
        print(f"Response status code: {res.status_code}")
        exit(1)

    table = tables[0]

    df = pd.read_html(StringIO(str(table)))[0]  # read the html into a pandas dataframe
    return (list(df[0].Symbol))

tickers = get_sp500_companies()

def get_history(ticker):
    pass

for ticker in tickers:
    get_history(ticker)
