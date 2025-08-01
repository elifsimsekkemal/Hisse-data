import time
import requests
import pandas as pd
from selenium import webdriver
from bs4 import BeautifulSoup 
from selenium.webdriver.common.by import By 



driver = webdriver.Chrome()

driver.get("https://www.strateji.com.tr/tr/bist/hisseler-tarihsel/index.asp")

time.sleep(2)

close_button = driver.find_element(By.XPATH, "/html/body/div[3]/div/div/a")
close_button.click()

time.sleep(2)

day_buttons = driver.find_element(By.XPATH,"/html/body/article/div/div/div/ul/li[2]/div[2]/form/ul/li[1]/div/select[1]/option[11]")
day_buttons.click()

time.sleep(1)

list_button = driver.find_element(By.XPATH, "/html/body/article/div/div/div/ul/li[2]/div[2]/form/ul/li[2]/div/input")
list_button.click()

time.sleep(1)

page_content = driver.page_source
time.sleep(5)

soup = BeautifulSoup(page_content, "html.parser")
target_div = soup.find("div", class_ = "stocksHistorical")


elements = target_div.find_all("li", class_= "ln-a")

name_data = []
close_value = []


for row in elements:
    name = row.find("p", class_ = "column1").get_text()
    close = row.find("p", class_ = "column3").get_text()
    name_data.append(name)
    close_value.append(close)
    print(name)

for i in range(len(name_data)):
    print(f"Name: {name_data[i]}  Close: {close_value[i]}")

db = pd.DataFrame({"Hisse Adı": name_data, "Kapanış": close_value})

print(db)

db.to_excel("data.xlsx")

time.sleep(2)


driver.quit()



# target_div = soup.find_all(class_ = "stocksHistorical")

# print(len(target_div))

#elements = target_div.find_all(class_= "ln-a")

#print(elements[0])







