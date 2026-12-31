
import cv2

# Read the colour image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Convert colour image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display both images
    cv2.imshow("Original Colour Image", img)
    cv2.imshow("Grayscale Image", gray)

    # Save grayscale image
    cv2.imwrite("grayscale.jpg", gray)

    print("Image converted to grayscale successfully!")
    print("Output saved as grayscale.jpg")

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
