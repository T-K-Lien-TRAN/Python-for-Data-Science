from load_image import ft_load
import numpy as np
from numpy import array
import matplotlib.pyplot as plt


def ft_invert(array) -> array:
    """Inverts the color of the image received."""
    result = 255 - array
    plt.figure()
    plt.imshow(result)
    plt.title("Invert")
    return result

def ft_red(array) -> array:
    """Keep only the red channel."""
    result = array.copy()
    result[:, :, 1] = result[:, :, 1] * 0
    result[:, :, 2] = result[:, :, 2] * 0
   
    plt.figure()
    plt.imshow(result)
    plt.title("Red")
    return result

def ft_green(array) -> array:
    """Keep only the green channel."""    
    result = array.copy()
    result[:, :, 0] = result[:, :, 0] - result[:, :, 0]
    result[:, :, 2] = result[:, :, 2] - result[:, :, 2]
    
    plt.figure()
    plt.imshow(result)
    plt.title("Green")
    return result

def ft_blue(array) -> array:
    """Keep only the blue channel."""
    result = array.copy()
    result[:, :, 0] = 0
    result[:, :, 1] = 0

    plt.figure()
    plt.imshow(result)
    plt.title("Blue")
    return result

def ft_grey(array) -> array:
    """Keep only the grey channel."""
    result = np.sum(array, axis=2) / 3
    result= result.astype(np.uint8)

    plt.figure()
    plt.imshow(result, cmap="gray", vmin=0, vmax=255)
    plt.title("Grey")
    return result

def main():
    """Pimp image"""
    try:
        array = ft_load("landscape.jpg")
        if array is None:
            return
        print(array)

        # Display the original image.
        plt.figure()
        plt.imshow(array)
        plt.title("Original")

        # Display the transformed images.
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
