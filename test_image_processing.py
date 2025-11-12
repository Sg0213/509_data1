import unittest
import numpy as np
import matplotlib.pyplot as plt
from image_processing import change_background_color

class TestChangeBackgroundColor(unittest.TestCase):

    def setUp(self):
        self.input_path = "test_input.png"
        self.output_path = "test_output.png"
        # Create a simple image with a red background and a green square
        image_data = np.full((10, 10, 3), [255, 0, 0], dtype=np.uint8)
        image_data[2:8, 2:8] = [0, 255, 0] # Green square
        plt.imsave(self.input_path, image_data)

    def tearDown(self):
        import os
        if os.path.exists(self.input_path):
            os.remove(self.input_path)
        if os.path.exists(self.output_path):
            os.remove(self.output_path)

    def test_change_background_color(self):
        old_color = [255, 0, 0] # Red
        new_color = [0, 0, 255] # Blue
        change_background_color(self.input_path, self.output_path, old_color, new_color, tolerance=0.1)

        # Verify the output image
        output_image = plt.imread(self.output_path)

        # The background should be blue
        # Note: matplotlib saves images in float format [0,1]
        blue_color_float = np.array(new_color) / 255.0
        self.assertTrue(np.allclose(output_image[0, 0, :3], blue_color_float))

        # The green square should remain green
        green_color_float = np.array([0, 255, 0]) / 255.0
        self.assertTrue(np.allclose(output_image[4, 4, :3], green_color_float))

if __name__ == '__main__':
    unittest.main()
