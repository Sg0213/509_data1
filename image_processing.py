import matplotlib.pyplot as plt
import numpy as np

def has_vertical_reflection(filepath: str, tolerance: float = 0.01) -> bool:
    """
    Checks if an image has a vertical reflection.

    Args:
        filepath: The path to the image file.
        tolerance: The tolerance for comparing the two halves of the image.

    Returns:
        True if the image has a vertical reflection, False otherwise.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is not a PNG image.
    """
    if not filepath.lower().endswith('.png'):
        raise ValueError("File must be a PNG image.")

    try:
        image = plt.imread(filepath)
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found at: {filepath}")

    height, width, _ = image.shape
    mid = width // 2
    left_half = image[:, :mid]
    right_half = image[:, mid:]

    # If the width is odd, the middle column is ignored.
    if width % 2 != 0:
        right_half = image[:, mid+1:]

    right_half_flipped = np.fliplr(right_half)

    # Ensure the halves have the same shape before comparing
    if left_half.shape != right_half_flipped.shape:
        return False

    return np.allclose(left_half, right_half_flipped, atol=tolerance)
