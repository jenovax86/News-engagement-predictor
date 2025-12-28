import random
import os
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from constants import WEBDRIVER_TIMEOUT, NAVBAR_TAB_LIMIT_SIZE


class Crawler:
    def __init__(self, url: str):
        self.url = url
        self.user_agents = [
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
        ]

    def add_options(self):
        options = Options()
        proxy = os.getenv("PROXY")
        user_agent = random.choice(self.user_agents)
        options.add_argument("--start-maximized")
        options.add_argument("--enable-javascript")
        options.add_argument(f"--user-agent={user_agent}")
        options.add_argument(f"--proxy-server={proxy}")
        return options

    def get_articles(self, driver):
        news_articles = []
        elements = driver.find_elements(
            (By.XPATH), "//ul[@class = 'sc-5eaafc6a-2 gWirVa']/li"
        )
        tabs = [
            element.text.lower() if element.text.lower() != "sport" else None
            for element in elements
        ]
        for tab in tabs:
            if tab == None:
                continue
            driver.get(f"{self.url}/{tab}")

            WebDriverWait(driver, WEBDRIVER_TIMEOUT).until(
                EC.presence_of_all_elements_located(
                    (By.XPATH, "//div[@data-testid = 'anchor-inner-wrapper']/a")
                )
            )
            news_wrappers = driver.find_elements(
                (By.XPATH), "//div[@data-testid = 'anchor-inner-wrapper']/a"
            )
            news_links = [
                news.get_attribute("href")
                for news in news_wrappers
                if news.get_attribute("data-testid") != "mainNavigationLink"
            ]
            articles = [
                news
                for news in news_links
                if news.startswith("https://www.bbc.com/news/articles/")
            ]
            news_articles.extend(articles)
        return news_articles

    def parse_articles(self, driver, article):
        soup = BeautifulSoup(article, "html.parser")

    def scrapper(self, selector, attribute, atrribute_value):
        news_data = []
        options = self.add_options()
        driver = webdriver.Chrome(options=options)
        driver.get(self.url)
        WebDriverWait(driver, WEBDRIVER_TIMEOUT).until(
            EC.presence_of_all_elements_located(
                (By.XPATH, f"//{selector}[@{attribute} = '{atrribute_value}']")
            )
        )
        news_articles = self.get_articles(driver)
            

        driver.quit()
