import cv2
import matplotlib.pyplot as plt

# Read the image
img = cv2.imread(r"C:\Users\gundu\Downloads\dragon-fruit-whole-halved-with-leaves.jpg")

# Check image
if img is None:
    print("Image not found")
else:
    print("Image loaded successfully")
    print("Image size:", img.shape)

    # Split image into color channels
    blue, green, red = cv2.split(img)

    # Calculate histograms
    blue_hist = cv2.calcHist([blue], [0], None, [256], [0, 256])
    green_hist = cv2.calcHist([green], [0], None, [256], [0, 256])
    red_hist = cv2.calcHist([red], [0], None, [256], [0, 256])

    # Resize original image
    original = cv2.resize(img, (600, 400))

    # Display original image
    cv2.imshow("Original Image", original)

    # Display color histograms
    plt.plot(blue_hist, color='blue', label='Blue')
    plt.plot(green_hist, color='green', label='Green')
    plt.plot(red_hist, color='red', label='Red')

    plt.title("Color Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.legend()
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()
