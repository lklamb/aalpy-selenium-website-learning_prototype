import Data
from WebpageInteractor import WebpageInteractor
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

options = Options()
options.add_experimental_option("excludeSwitches", ["enable-logging"])
driver = webdriver.Chrome(options=options)
driver.get(Data.link)
sleep(5)

buttons = driver.find_elements(By.TAG_NAME, "button")
if len(buttons) > 0:
    print(str(len(buttons)) + " buttons found")

for i,button in enumerate(buttons):
    print("trying to click button with index " + str(i) + " on page " + driver.current_url)
    button.click()
    sleep(5)
    print("now on page " + driver.current_url)

