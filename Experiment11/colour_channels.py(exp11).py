
import cv2

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Separate colour channels
    blue, green, red = cv2.split(img)

    # Display original and grayscale images
    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)

    # Display individual colour channels
    cv2.imshow("Red Channel", red)
    cv2.imshow("Green Channel", green)
    cv2.imshow("Blue Channel", blue)

    # Save output images
    cv2.imwrite("grayscale.jpg", gray)
    cv2.imwrite("red.jpg", red)
    cv2.imwrite("green.jpg", green)
    cv2.imwrite("blue.jpg", blue)

    print("Grayscale and colour channels displayed successfully!")
    print("All images saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
