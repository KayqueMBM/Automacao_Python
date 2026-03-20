import pyautogui
import time

pyautogui.PAUSE = 1

pyautogui.press("win")  
pyautogui.write("google chrome")
pyautogui.press("enter")

time.sleep(1)
pyautogui.click(x=524, y= 454)

pyautogui.write("chatgpt")
pyautogui.press("enter")

time.sleep(1)
pyautogui.click(x=200, y=396)

pyautogui.write("Me de dicas de como usar a linguagem Python.")
pyautogui.press("enter")