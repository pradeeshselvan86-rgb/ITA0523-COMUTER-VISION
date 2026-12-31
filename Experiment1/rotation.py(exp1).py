
import cv2

# Read the input image
img = cv2.imread("input.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found!")
else:
    # Rotate image by 90 degrees
    rotate90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Rotate image by 180 degrees
    rotate180 = cv2.rotate(img, cv2.ROTATE_180)

    # Rotate image by 270 degrees
    rotate270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display original and rotated images
    cv2.imshow("Original Image", img)
    cv2.imshow("90 Degree Rotation", rotate90)
    cv2.imshow("180 Degree Rotation", rotate180)
    cv2.imshow("270 Degree Rotation", rotate270)

    # Save the rotated images
    cv2.imwrite("rotate90.jpg", rotate90)
    cv2.imwrite("rotate180.jpg", rotate180)
    cv2.imwrite("rotate270.jpg", rotate270)

    print("All rotated images saved successfully!")

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
