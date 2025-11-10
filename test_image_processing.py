import unittest
import numpy as np
import matplotlib.pyplot as plt
from image_processing import has_vertical_reflection

class TestHasVerticalReflection(unittest.TestCase):

    def setUp(self):
        # Create a non-reflective image for testing
        self.non_reflective_image_path = "non_reflective.png"
        image_data = np.array([[[255, 0, 0], [0, 255, 0]],
                                [[0, 0, 255], [255, 255, 0]]], dtype=np.uint8)
        plt.imsave(self.non_reflective_image_path, image_data)

        # Create a reflective image for testing
        self.reflective_image_path = "reflective.png"
        left_half = np.array([[[255, 0, 0], [0, 255, 0]],
                                [[0, 0, 255], [255, 255, 0]]], dtype=np.uint8)
        right_half = np.fliplr(left_half)
        reflective_image_data = np.concatenate((left_half, right_half), axis=1)
        plt.imsave(self.reflective_image_path, reflective_image_data)

    def tearDown(self):
        import os
        os.remove(self.non_reflective_image_path)
        os.remove(self.reflective_image_path)

    def test_has_vertical_reflection_positive(self):
        self.assertTrue(has_vertical_reflection(self.reflective_image_path))

    def test_has_vertical_reflection_negative(self):
        self.assertFalse(has_vertical_reflection(self.non_reflective_image_path))

    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            has_vertical_reflection("non_existent_file.png")

    def test_invalid_file_type(self):
        with self.assertRaises(ValueError):
            has_vertical_reflection("image.jpg")

if __name__ == '__main__':
    unittest.main()
