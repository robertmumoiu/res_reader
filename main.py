import cv2
from functions import process, extract_color, find_bands
from config import colors, hsv_colors

image_name = "1Mohm.png"

def main():
    try:
        image, image_hsv = process(image_name)

        bands = []
        for color_name in hsv_colors.keys():
            color = extract_color(image_hsv, color_name)
            if color is not None:
                found_bands = find_bands(color)

                for band in found_bands:
                    band["color"] = color_name
                    bands.append(band)

        if len(bands) == 0:
            print("No color bands detected")
            return

        bands = sorted(bands, key=lambda b: b["center"])

        colors_res = [b["color"] for b in bands]

        if len(colors_res) == 3 or len(colors_res) == 4:
            b1 = colors[colors_res[0]]
            b2 = colors[colors_res[1]]
            b3_multiplier = colors[colors_res[2]]

            ohms = (b1*10 + b2) * (10**b3_multiplier)

            tolerance = 20
            if len(colors_res) == 3:
                tolerance = 20
            else:
                b4_tol = colors_res[3]
                if b4_tol == "Golden":
                    tolerance = 5
                elif b4_tol == "Silver":
                    tolerance = 10
                elif b4_tol == "Brown":
                    tolerance = 1
                elif b4_tol == "Red":
                    tolerance = 2

        elif len(colors_res) == 5:
            b1 = colors[colors_res[0]]
            b2 = colors[colors_res[1]]
            b3 = colors[colors_res[2]]
            b4_multiplier = colors[colors_res[3]]

            ohms = (b1*100 + b2*10 + b3) * (10**b4_multiplier)
            b5_tol = colors_res[4]
            tolerance = 20
            if b5_tol == "Golden":
                tolerance = 5
            elif b5_tol == "Silver":
                tolerance = 10
            elif b5_tol == "Brown":
                tolerance = 1
            elif b5_tol == "Red":
                tolerance = 2

        else:
            print("Couldn't detect the minimum of 3 color bands to calculate the resistance")

        if len(colors_res) >= 3:
            if ohms >= 1e6:
                print(f"Resistance: {ohms/1e6} MΩ")
            elif ohms >= 1e3:
                print(f"Resistance: {ohms/1e3} kΩ")
            else:
                print(f"Resistance: {ohms} Ω")

            print(f"Tolerance: ±{tolerance}%")

    except Exception as e:
        print(f"Error found!: {e}")

if __name__ == "__main__":
    main()


