import pyautogui
import time

print("responde")
time.sleep(5)
for _ in range(10):
    pyautogui.write("caca")
    pyautogui.press("enter")
    time.sleep(0.2)