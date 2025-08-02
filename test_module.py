# test_module.py

import unittest
import os

class TestSeaLevelPredictor(unittest.TestCase):
    def test_sea_level_plot_exists(self):
        """Check that the sea_level_plot.png was created."""
        self.assertTrue(os.path.exists("sea_level_plot.png"), "Plot file was not found.")
