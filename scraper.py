from curl_cffi import requests
from bs4 import BeautifulSoup
from time import sleep
from random import randrange
from urllib.parse import urljoin

from config import PROXY, HEADERS,URL

session = requests.Session(impersonate="chrome")
session.proxies.update(PROXY)
session.headers.update(HEADERS)


def get_url(url):
    try:
        response = session.get(url,timeout=10)
        response.raise_for_status()
        response.encoding = "utf-8"
        return response
    except requests.RequestsError as e:
        print(f"[ERROR] failed request{url} -> {e}")
        return None

def parse_html(response):
    return BeautifulSoup(response.text,"lxml")

def navigation_count(soup):
    page_count = int(soup.find("span",class_="navigations").find_all("a")[-1].text)
    return page_count

def card_url(page_count):
    for page in range(1,page_count + 1):
        url = URL.format(page)
        try:
            response = session.get(url,timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            articles_url = soup.find_all("a",class_="post-title-a")

            for au in articles_url:
                art_url = au.get("href")
                full_url = urljoin(URL, art_url)
                yield full_url

            sleep(randrange(2,5))

        except requests.RequestsError as e:
            print(f"[ERROR] failed request{url} -> {e}")
            return None
            



def run():
    response = get_url(URL)

    if response is None:
        return None

    soup = parse_html(response)
    
    page_count = navigation_count(soup)

    urls = card_url(page_count)

    return urls