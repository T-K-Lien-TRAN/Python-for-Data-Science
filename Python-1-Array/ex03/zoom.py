from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def main():
    """Load an image and display a 400-by-400 grayscale crop."""
    try:
        pixels = ft_load("animal.jpeg")
        if pixels is None:
            return

        print(pixels)

        if pixels.shape[0] < 500 or pixels.shape[1] < 850:
            raise ValueError(
                "The image is too small for the selected crop."
            )
        # Slice the RGB image: [rows, columns, channels].
        cropped = pixels[100:500, 450:850, :]

        # Convert the crop from RGB to grayscale.
        zoomed = np.array(Image.fromarray(cropped).convert("L"))

        # Add the channel dimension.
        zoomed = np.expand_dims(zoomed, axis=2)

        # Display both possible shapes.
        print(f"New shape after slicing: {zoomed.shape} or {zoomed.shape[:2]}")
        print(zoomed)

        plt.imshow(zoomed[:, :, 0], cmap="gray", vmin=0, vmax=255)
        plt.xlabel("X (pixels)")
        plt.ylabel("Y (pixels)")
        plt.title("Zoomed image")
        plt.show()

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()