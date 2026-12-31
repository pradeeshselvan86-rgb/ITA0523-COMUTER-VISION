
import cv2
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Separate RGB channels
    blue, green, red = cv2.split(img)

    # Calculate and display RGB histograms
    plt.figure(figsize=(10, 6))

    plt.subplot(3, 1, 1)
    plt.hist(red.ravel(), 256, [0, 256], color='red')
    plt.title("Red Channel Histogram")
    plt.xlabel("Intensity")
    plt.ylabel("Frequency")

    plt.subplot(3, 1, 2)
    plt.hist(green.ravel(), 256, [0, 256], color='green')
    plt.title("Green Channel Histogram")
    plt.xlabel("Intensity")
    plt.ylabel("Frequency")

    plt.subplot(3, 1, 3)
    plt.hist(blue.ravel(), 256, [0, 256], color='blue')
    plt.title("Blue Channel Histogram")
    plt.xlabel("Intensity")
    plt.ylabel("Frequency")

    plt.tight_layout()

    # Display original image
    cv2.imshow("Original Image", img)

    # Display histograms
    plt.show()

    print("RGB intensity histograms displayed successfully!")

    cv2.destroyAllWindows()
