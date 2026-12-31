
import cv2

# Read the input image
img = cv2.imread("input.jpg")

# Check whether image is loaded successfully
if img is None:
    print("Image not loaded successfully!")
else:
    print("Image loaded successfully!")

    # Get image properties
    height, width, channels = img.shape

    # Display image properties
    print("Image Width:", width)
    print("Image Height:", height)
    print("Number of Channels:", channels)

    # Display the image
    cv2.imshow("Input Image", img)

    # Wait and close window
    cv2.waitKey(0)
    cv2.destroyAllWindows()
