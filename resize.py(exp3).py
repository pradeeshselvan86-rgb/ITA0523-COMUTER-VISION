
import cv2

# Read input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Resize using Nearest Neighbour
    nearest = cv2.resize(img, (500, 500),
                         interpolation=cv2.INTER_NEAREST)

    # Resize using Bilinear
    bilinear = cv2.resize(img, (500, 500),
                          interpolation=cv2.INTER_LINEAR)

    # Resize using Bicubic
    bicubic = cv2.resize(img, (500, 500),
                         interpolation=cv2.INTER_CUBIC)

    # Display results
    cv2.imshow("Original Image", img)
    cv2.imshow("Nearest Neighbour", nearest)
    cv2.imshow("Bilinear", bilinear)
    cv2.imshow("Bicubic", bicubic)

    # Save images
    cv2.imwrite("nearest.jpg", nearest)
    cv2.imwrite("bilinear.jpg", bilinear)
    cv2.imwrite("bicubic.jpg", bicubic)

    print("All resized images saved successfully!")

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
