import cv2
import numpy as np
from config import hsv_colors

def process(image_read, max_width=800):
    image = cv2.imread(image_read)

    height, width = image.shape[:2]
    if width > max_width:
        new_dim = (max_width, int(height * max_width / width))
        image = cv2.resize(image, new_dim, interpolation=cv2.INTER_AREA)

    image_hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    return image, image_hsv

def extract_color(image_hsv, col):
    limits = hsv_colors.get(col)

    color = cv2.inRange(image_hsv, limits["down"], limits["up"])
    return color

def find_bands(col, min_area=100):
    contours, _ = cv2.findContours(col, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    found_bands = []

    for contour in contours:
        area = cv2.contourArea(contour)
        if area > min_area:
            x, y, w, h = cv2.boundingRect(contour)
            center = x + int(w / 2)

            found_bands.append( {"x": x, "y": y, "w": w, "h": h, "center": center} )

    return found_bands