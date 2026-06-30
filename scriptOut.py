from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.chrome.options import Options
import os
import time

options = Options()
options.binary_location = "/usr/bin/brave"
options.add_argument('--ignore-certificate-errors')

service = Service(executable_path="./chromedriver")
driver = webdriver.Chrome(service=service , options=options)

uni_url = os.getenv("uniURL")
driver.get(uni_url)

WebDriverWait(driver,3).until(
    ec.presence_of_element_located((By.ID, "username"))
)

userName = os.getenv("wifiUserName")
input_userName = driver.find_element(By.ID , "username" )
input_userName.send_keys(userName)

password = os.getenv("wifiPw")
input_password = driver.find_element(By.ID , "password")
input_password.send_keys(password + Keys.ENTER)

signOut = driver.find_element(By.ID , "loginbutton")
signOut.click()

time.sleep(3)
driver.quit()
