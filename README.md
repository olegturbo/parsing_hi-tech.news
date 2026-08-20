# Hi-Tech News Scraper

A simple Python scraper that collects article URLs from [hi-tech.news](https://hi-tech.news) by walking through all listing pages, then saves them locally to a text file.

## Project structure

```
.
├── config.py    # Settings: paths, headers, proxy, target URL
├── scraper.py   # Scraping logic (requests, parsing, pagination)
├── save.py      # Saving results to a file
└── main.py      # Entry point
```

## How it works

1. A request is made to the first page to determine the total number of pages (`navigation_count`).
2. All pages are traversed, extracting article links (`card_url`).
3. The collected links are saved to `data/data.txt`, one per line.

## Requirements

- Python 3.10+
- Tor running locally on port `9050` (SOCKS5 proxy)

## Installation

```bash
pip install curl_cffi beautifulsoup4 lxml
```

## Usage

```bash
python main.py
```

The output will be saved to `data/data.txt`.

## Configuration

All settings are located in `config.py`:

| Variable | Description |
|---|---|
| `URL` | Template for the paginated URL |
| `HEADERS` | HTTP headers (user-agent, etc.) |
| `PROXY` | Tor proxy address (SOCKS5) |
| `SAVE_PATH` | Output file path |

## Notes

- A random delay (2-5 seconds) is added between page requests to avoid rate limiting.
- Request errors are printed to the console without stopping the scraper.
