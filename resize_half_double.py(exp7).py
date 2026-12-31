
import cv2

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Get original dimensions
    height, width = img.shape[:2]

    # Resize to half dimensions
    half = cv2.resize(img, (width // 2, height // 2))

    # Resize to double dimensions
    double = cv2.resize(img, (width * 2, height * 2))

    # Display all images
    cv2.imshow("Original Image", img)
    cv2.imshow("Half Size Image", half)
    cv2.imshow("Double Size Image", double)

    # Save resized images
    cv2.imwrite("half_size.jpg", half)
    cv2.imwrite("double_size.jpg", double)

    print("Original Size:", width, "x", height)
    print("Half Size:", width // 2, "x", height // 2)
    print("Double Size:", width * 2, "x", height * 2)

    print("Images resized and saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
