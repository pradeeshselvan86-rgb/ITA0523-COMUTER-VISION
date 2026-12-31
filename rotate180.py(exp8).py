
import cv2

# Read input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Get original dimensions
    height, width = img.shape[:2]

    print("Original Image Dimensions:")
    print("Width:", width)
    print("Height:", height)

    # Rotate image by 180 degrees
    rotated = cv2.rotate(img, cv2.ROTATE_180)

    # Get rotated dimensions
    new_height, new_width = rotated.shape[:2]

    print("\nRotated Image Dimensions:")
    print("Width:", new_width)
    print("Height:", new_height)

    # Verify dimensions
    if width == new_width and height == new_height:
        print("\nDimensions verified successfully!")
    else:
        print("\nDimensions verification failed!")

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Rotated Image - 180 Degrees", rotated)

    # Save output
    cv2.imwrite("rotated_180.jpg", rotated)

    print("\nImage saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
