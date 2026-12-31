import cv2

# Read the image
img = cv2.imread(r"C:\Users\gundu\Downloads\dragon-fruit-whole-halved-with-leaves.jpg")

# Check image
if img is None:
    print("Image not found")
else:
    print("Image loaded successfully")
    print("Image size:", img.shape)

    # Resize image into bigger size
    bigger = cv2.resize(img, None, fx=1.5, fy=1.5,
                        interpolation=cv2.INTER_LINEAR)

    # Resize image into smaller size
    smaller = cv2.resize(img, None, fx=0.5, fy=0.5,
                         interpolation=cv2.INTER_AREA)

    # Resize images for display
    original = cv2.resize(img, (400, 300))
    bigger_display = cv2.resize(bigger, (600, 400))
    smaller_display = cv2.resize(smaller, (300, 200))

    # Display images
    cv2.imshow("Original Image", original)
    cv2.imshow("Bigger Image", bigger_display)
    cv2.imshow("Smaller Image", smaller_display)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
