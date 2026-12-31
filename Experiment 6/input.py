import cv2
import numpy as np

# Read the image
img = cv2.imread(r"C:\Users\gundu\Downloads\dragon-fruit-whole-halved-with-leaves.jpg")

# Check image
if img is None:
    print("Image not found")
else:
    print("Image loaded successfully")
    print("Image size:", img.shape)

    # Create kernel
    kernel = np.ones((5, 5), np.uint8)

    # Apply Erosion
    eroded = cv2.erode(img, kernel, iterations=1)

    # Resize images
    original = cv2.resize(img, (600, 400))
    eroded = cv2.resize(eroded, (600, 400))

    # Display images
    cv2.imshow("Original Image", original)
    cv2.imshow("Eroded Image", eroded)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
