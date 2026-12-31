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

    # Apply Dilation
    dilated = cv2.dilate(img, kernel, iterations=1)

    # Resize images
    original = cv2.resize(img, (600, 400))
    dilated = cv2.resize(dilated, (600, 400))

    # Display images
    cv2.imshow("Original Image", original)
    cv2.imshow("Dilated Image", dilated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
