from dotenv import load_dotenv

from crawler import Crawler

load_dotenv()
def main():
    web_scrapper = Crawler(url="https://www.bbc.com")
    web_scrapper.scrapper('div','id','__next')


if __name__ == "__main__":
    main()
