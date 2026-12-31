
import cv2
import matplotlib.pyplot as plt

# Read the colour image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Separate RGB channels
    blue, green, red = cv2.split(img)

    # Display individual channels
    cv2.imshow("Red Channel", red)
    cv2.imshow("Green Channel", green)
    cv2.imshow("Blue Channel", blue)

    # Plot histograms
    plt.figure(figsize=(10, 6))

    plt.subplot(3, 1, 1)
    plt.hist(red.ravel(), 256, [0, 256], color='red')
    plt.title("Red Channel Histogram")

    plt.subplot(3, 1, 2)
    plt.hist(green.ravel(), 256, [0, 256], color='green')
    plt.title("Green Channel Histogram")

    plt.subplot(3, 1, 3)
    plt.hist(blue.ravel(), 256, [0, 256], color='blue')
    plt.title("Blue Channel Histogram")

    plt.tight_layout()
    plt.show()

    # Save individual channels
    cv2.imwrite("red_channel.jpg", red)
    cv2.imwrite("green_channel.jpg", green)
    cv2.imwrite("blue_channel.jpg", blue)

    print("RGB channels separated successfully!")
    print("Histograms plotted successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
