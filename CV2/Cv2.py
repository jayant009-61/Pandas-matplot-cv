# import cv2

# img = cv2.imread('CV2/images.jpeg')
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# cv2.imshow('Original', img)
# cv2.imshow('Grayscale', gray)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#****************************************************************************************

# import cv2

# # Load Image
# img = cv2.imread('CV2/images.jpeg')                # Read image
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # Convert to grayscale

# # Show Image
# # cv2.imshow('Original', img)
# cv2.imshow('Gray', gray)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#****************************************************************************************

# import cv2

# img = cv2.imread('CV2/apple.jpeg')   

# cv2.imshow("Original Image", img)

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# cv2.imshow("Grayscale Image", gray)

# resized = cv2.resize(img, (400, 400))  
# cv2.imshow("Resized Image", resized)

# cv2.rectangle(img, (25, 55), (200, 200), (0,255,0), 3) 
# cv2.imshow("Rectangle Drawn", img)

# cv2.imwrite("gray_image.jpg", gray)

# canny=cv2.Canny(img, 100,150)
# cv2.imshow("canny",canny)

# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# crop = img[70:50, 50:50]
# cv2.imshow('crop', crop)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# flipped = cv2.flip(img, 1)
# cv2.imshow('flipped', flipped)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# rot = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
# cv2.imshow('rot', rot)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# M = cv2.getRotationMatrix2D((100,100), 45, 1)
# result = cv2.warpAffine(img, M, (300, 300))
# cv2.imshow('rotationmatrix', result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# result = cv2.line(img, (0,0), (100,100), (255,0,0), 2)
# cv2.imshow('rotationmatrix', result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# result = cv2.rectangle(img, (50,50), (200,200), (0,255,0), 3)
# cv2.imshow('rotationmatrix', result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# result = cv2.circle(img, (150,150), 50, (0,0,255), 1)
# cv2.imshow('rotationmatrix', result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#*********************************************************************************************************************

# import cv2
# img = cv2.imread('CV2/images.jpeg') 
# result = cv2.putText(img, 'Hello', (10,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
# cv2.imshow('rotationmatrix', result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()