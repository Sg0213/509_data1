import matplotlib.pyplot as plt
import numpy as np

def change_background_color(input_path: str, output_path: str, old_color: list, new_color: list, tolerance: float = 0.1):
    """
    Changes the background color of an image.

    Args:
        input_path: The path to the input image file.
        output_path: The path to save the modified image file.
        old_color: The RGB color to be replaced (e.g., [0, 0, 0] for black).
        new_color: The new RGB color (e.g., [0, 0, 255] for blue).
        tolerance: The tolerance for color matching.
    """
    try:
        image = plt.imread(input_path)
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found at: {input_path}")

    # Convert colors to the [0, 1] float range used by matplotlib
    old_color_float = np.array(old_color) / 255.0
    new_color_float = np.array(new_color) / 255.0

    # Create a mask for the old background color
    # This works for RGB images. For RGBA, we only consider the first 3 channels.
    if image.shape[2] == 4: # RGBA
        image_rgb = image[..., :3]
    else: # RGB
        image_rgb = image

    distance = np.linalg.norm(image_rgb - old_color_float, axis=-1)
    mask = distance < tolerance

    # Change the color of the non-transparent part of the image
    if image.shape[2] == 4: # RGBA
        # Ensure we don't change the color of transparent pixels
        alpha_channel = image[..., 3]
        mask = np.logical_and(mask, alpha_channel > 0)
        # Create a new image with the new background color
        new_image = np.copy(image)
        new_image[mask, :3] = new_color_float[:3]
        plt.imsave(output_path, new_image)
    else: # RGB
        image[mask] = new_color_float
        plt.imsave(output_path, image)
