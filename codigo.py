import pyautogui
import time

pyautogui.PAUSE = 1

pyautogui.press("win")  
pyautogui.write("google chrome")
pyautogui.press("enter")

pyautogui.write("chatgpt")
pyautogui.press("enter")

time.sleep(1)

pyautogui.write("Me de dicas de como usar a linguagem Python.")
pyautogui.press("enter")