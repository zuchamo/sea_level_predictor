# main.py

import sea_level_predictor
import unittest
from test_module import TestSeaLevelPredictor

# Run the function to create the sea level plot
sea_level_predictor.draw_plot()

# Run the unit tests
if __name__ == "__main__":
    unittest.main()
