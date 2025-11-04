import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()       # Capture frame-by-frame
    if not ret:
        break
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2BGRA)
    frame=cv2.flip(frame, 1)



    cv2.imshow('Webcam', frame)   # Display the frame

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()                     # Release the camera
cv2.destroyAllWindows()           # Close all windows

6