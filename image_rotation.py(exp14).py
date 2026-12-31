
import cv2

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Rotate image by 90 degrees clockwise
    rotate90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Rotate image by 270 degrees clockwise
    rotate270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display all three images
    cv2.imshow("Original Image", img)
    cv2.imshow("90 Degree Rotation", rotate90)
    cv2.imshow("270 Degree Rotation", rotate270)

    # Save rotated images
    cv2.imwrite("rotate90.jpg", rotate90)
    cv2.imwrite("rotate270.jpg", rotate270)

    print("Original and rotated images displayed successfully!")
    print("90 degree image saved as rotate90.jpg")
    print("270 degree image saved as rotate270.jpg")

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
