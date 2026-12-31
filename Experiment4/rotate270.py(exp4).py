
import cv2

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Rotate image by 270 degrees clockwise
    rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display original and rotated images
    cv2.imshow("Original Image", img)
    cv2.imshow("270 Degree Clockwise Rotation", rotated)

    # Save rotated image
    cv2.imwrite("rotated_270.jpg", rotated)

    print("Image rotated by 270 degrees clockwise successfully!")
    print("Output saved as rotated_270.jpg")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
