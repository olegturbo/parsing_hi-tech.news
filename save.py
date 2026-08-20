from config import SAVE_PATH
import json

def save_txt(urls):
    with open(SAVE_PATH,"w",encoding="utf-8") as file:
        for url in urls:
            file.write(url + "\n")
