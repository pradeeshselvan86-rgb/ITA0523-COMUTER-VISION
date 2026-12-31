
import cv2
import os

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Input image not found!")
else:
    # Convert colour image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Save grayscale image
    filename = "grayscale.jpg"
    cv2.imwrite(filename, gray)

    # Verify whether file was created
    if os.path.exists(filename):
        print("Grayscale image saved successfully!")
        print("File name:", filename)
    else:
        print("File creation failed!")

    # Display original and grayscale images
    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)

    # Close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
