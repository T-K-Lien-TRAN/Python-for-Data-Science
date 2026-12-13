from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def main():
    """Transpose an image and display a 400-by-400 grayscale crop."""
    try:
        pixels = ft_load("animal.jpeg", verbose=False)
        if pixels is None:
            return     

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
        print(f"The shape of image is: {zoomed.shape} or {zoomed.shape[:2]}")
        print(zoomed)
    
        # Transpose the image
        transposed = np.transpose(zoomed[:, :, 0])
        
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)

        plt.imshow(transposed, cmap="gray", vmin=0, vmax=255)
        plt.xlabel("X (pixels)")
        plt.ylabel("Y (pixels)")
        plt.title("Transposed image")
        plt.show()

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
