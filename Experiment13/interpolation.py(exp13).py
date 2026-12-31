
import cv2

# Read input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Get original dimensions
    height, width = img.shape[:2]

    # Resize using Nearest Neighbour
    nearest = cv2.resize(
        img, (width * 2, height * 2),
        interpolation=cv2.INTER_NEAREST
    )

    # Resize using Bilinear
    bilinear = cv2.resize(
        img, (width * 2, height * 2),
        interpolation=cv2.INTER_LINEAR
    )

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Nearest Neighbour", nearest)
    cv2.imshow("Bilinear Interpolation", bilinear)

    # Save resized images
    cv2.imwrite("nearest.jpg", nearest)
    cv2.imwrite("bilinear.jpg", bilinear)

    print("Image resized successfully!")
    print("Nearest Neighbour and Bilinear results saved.")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
