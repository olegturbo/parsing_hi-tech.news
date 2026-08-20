from scraper import run
from save import save_txt

if __name__ == "__main__":
    urls = run()
    if urls:
        save_txt(urls)