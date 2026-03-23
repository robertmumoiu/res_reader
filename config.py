import numpy as np

colors = { "Silver": -2, "Golden": -1, "Black": 0, "Brown": 1, "Red": 2, "Orange": 3, "Yellow": 4, "Green": 5, "Blue": 6, "Violet": 7, "Grey": 8, "White": 9}

hsv_colors = { "Red": {"down": np.array([0, 100, 100]), "up": np.array([10, 255, 255]) },
               "Orange": {"down": np.array([10, 100, 100]), "up": np.array([25, 255, 255]) },
               "Yellow": {"down": np.array([25, 100, 100]), "up": np.array([35, 255, 255]) },
               "Green": {"down": np.array([35, 100, 100]), "up": np.array([85, 255, 255]) },
               "Blue": {"down": np.array([85, 100, 100]), "up": np.array([130, 255, 255]) },
               "Violet": {"down": np.array([130, 100, 100]), "up": np.array([170, 255, 255]) },

               "Brown": {"down": np.array([0, 50, 20]), "up": np.array([20, 255, 150]) },
               "Black": {"down": np.array([0, 0, 0]), "up": np.array([179, 255, 50]) },
               "White": {"down": np.array([0, 0, 200]), "up": np.array([179, 50, 255]) },
               "Grey": {"down": np.array([0, 0, 50]), "up": np.array([179, 50, 200]) },

               "Golden": {"down": np.array([15, 50, 100]), "up": np.array([35, 255, 200]) },
               "Silver": {"down": np.array([0, 0, 150]), "up": np.array([10, 255, 220]) },
               }