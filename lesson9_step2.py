from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math


def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

# Запуск браузера
browser = webdriver.Chrome()

# Переход на страницу
browser.get("http://suninjuly.github.io/redirect_accept.html")
# time.sleep(2)
button = browser.find_element(By.CSS_SELECTOR, "button.btn")
button.click()
time.sleep(2)

new_window = browser.window_handles[1]
browser.switch_to.window(new_window)

# # Находим поле ввода
x_element = browser.find_element(By.ID, 'input_value')
x = x_element.text
y = calc(x)

answer_input = browser.find_element(By.ID, "answer")
answer_input.send_keys(y)

# # time.sleep(5)
# browser.execute_script("window.scrollBy(0, 100);")
# check = browser.find_element(By.ID, "robotCheckbox")
# check.click()



# radio = browser.find_element(By.ID, "robotsRule")
# radio.click()



# # Находим кнопку
button = browser.find_element(By.CSS_SELECTOR, "button.btn")
# # browser.execute_script("return arguments[0].scrollIntoView(true);", button)
button.click()

# # Ждём, чтобы увидеть результат
time.sleep(5)