from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

options = Options()
options.add_argument("--disable-notifications")

chrome = webdriver.Chrome(service=Service('./chromedriver.exe'), options=options)
chrome.get("https://www.cnyes.com/usastock/hotprice.aspx?page=hot&kind=sp500")

trs = chrome.find_elements(By.TAG_NAME, "tr")
for tr in trs:
    a=tr.find_element(By.TAG_NAME, "a")
    print(a.text)
