
import cv2

# Read the input image
img = cv2.imread("input.jpg")

if img is None:
    print("Image not found!")
else:
    # Select rectangular ROI using mouse
    roi = cv2.selectROI("Select ROI", img)

    # Get ROI coordinates
    x, y, w, h = roi

    # Copy the selected ROI
    selected = img[y:y+h, x:x+w].copy()

    # Define destination location
    new_x = 100
    new_y = 100

    # Paste ROI at another location
    img[new_y:new_y+h, new_x:new_x+w] = selected

    # Display the result
    cv2.imshow("ROI Copied and Pasted", img)

    # Save the output image
    cv2.imwrite("roi_output.jpg", img)

    print("ROI copied and pasted successfully!")
    print("Output saved as roi_output.jpg")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
