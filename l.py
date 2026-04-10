import pickle
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.keys import Keys


driver = webdriver.Chrome()
url = 'https://www.youtube.com/channel/UCX6OQ3DkcsbYNE6H8uQQuVA/videos'
driver.get(url)
sleep(5)



meta_info_len = 0
xpath = '//ytd-app/div[@id="content"]//ytd-browse[@role="main"]//div[@id="primary"]/ytd-rich-grid-renderer/div[@id="contents"]/ytd-rich-item-renderer'
meta_info = driver.find_elements('xpath', xpath)


# Scroll until all videos are loaded
while meta_info_len!=len(meta_info):
    meta_info_len = len(meta_info)
    driver.find_element('xpath', '/html/body').send_keys(Keys.CONTROL + Keys.END)
    sleep(3)
    meta_info = driver.find_elements('xpath', xpath)

lst = []
for info in meta_info:
    lst.append(info.text)



with open('data,pickle', 'wb') as f:
    pickle.dump(lst, f)