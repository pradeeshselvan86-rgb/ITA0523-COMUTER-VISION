
import cv2

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Select rectangular ROI using mouse
    print("Select a rectangular region and press ENTER")

    roi = cv2.selectROI("Select ROI", img)

    # Extract the selected region
    x, y, w, h = roi
    selected = img[y:y+h, x:x+w]

    # Display selected region
    cv2.imshow("Extracted ROI", selected)

    # Save ROI as a separate image
    cv2.imwrite("extracted_roi.jpg", selected)

    print("ROI extracted successfully!")
    print("Selected Region Width:", w)
    print("Selected Region Height:", h)
    print("Saved as extracted_roi.jpg")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
