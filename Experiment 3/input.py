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

    # Apply Canny Edge Detection
    edges = cv2.Canny(gray, 100, 200)

    # Resize images
    original = cv2.resize(img, (600, 400))
    edges = cv2.resize(edges, (600, 400))

    # Display images
    cv2.imshow("Original Image", original)
    cv2.imshow("Canny Edge Image", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
