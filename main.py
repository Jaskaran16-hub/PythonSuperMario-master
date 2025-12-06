import pyautogui
import pygame as pg
from source.main import main

if __name__ == '__main__':
    main()
    pg.quit()

# Take a full screenshot and store it in a variable
screenshot_image = pyautogui.screenshot()

# Save a screenshot to file
pyautogui.screenshot("my_screenshot.png")

# Take a screenshot of a specific region
region_screenshot = pyautogui.screenshot(region=(0, 0, 500, 300))
# Captures a 500x300 region starting from (0,0)