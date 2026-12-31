import cv2

# Read the image
img = cv2.imread(r"C:\Users\gundu\Downloads\dragon-fruit-whole-halved-with-leaves.jpg")

# Check image
if img is None:
    print("Image not found")
else:
    print("Image loaded successfully")
    print("Image size:", img.shape)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply Histogram Equalization
    equalized = cv2.equalizeHist(gray)

    # Resize images
    original = cv2.resize(gray, (600, 400))
    equalized = cv2.resize(equalized, (600, 400))

    # Display images
    cv2.imshow("Original Grayscale Image", original)
    cv2.imshow("Histogram Equalized Image", equalized)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
