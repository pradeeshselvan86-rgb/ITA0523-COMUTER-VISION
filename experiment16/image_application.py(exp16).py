
import cv2

# Read input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    print("Image loaded successfully!")

    # 1. Image Rotation
    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # 2. Image Resizing
    height, width = img.shape[:2]

    half = cv2.resize(img, (width // 2, height // 2))
    double = cv2.resize(img, (width * 2, height * 2))

    # 3. Grayscale Conversion
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display all images
    cv2.imshow("Original Image", img)
    cv2.imshow("Rotated Image", rotated)
    cv2.imshow("Half Size Image", half)
    cv2.imshow("Double Size Image", double)
    cv2.imshow("Grayscale Image", gray)

    # Save output images
    cv2.imwrite("rotated.jpg", rotated)
    cv2.imwrite("half_size.jpg", half)
    cv2.imwrite("double_size.jpg", double)
    cv2.imwrite("grayscale.jpg", gray)

    print("Image rotation completed!")
    print("Image resizing completed!")
    print("Grayscale conversion completed!")
    print("All output images saved successfully!")

    # Close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
