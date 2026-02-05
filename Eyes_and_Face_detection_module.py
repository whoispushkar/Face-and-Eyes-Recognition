import cv2

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier("haarcascade_eye.xml")

if face_cascade.empty():
    raise IOError("Face cascade is empty")


if eye_cascade.empty():
        raise IOError("Eye cascade is empty")

cap = cv2.VideoCapture(0)

while True:
   

    ret, frame = cap.read()
    if not ret:
         break
    

    gray_scale = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray_scale, 1.1, 16)

     
    for (x,y,w,h) in faces:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 3)
        cv2.putText(frame, "face", ((x, y - 10)), cv2.FONT_HERSHEY_COMPLEX, 1.4, (0,0,255), 4)


        eyes_gray = gray_scale[y:y+h, x:x+w]
        eyes_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(eyes_gray, 1.1, 16)

        for (ex,ey,ew,eh) in eyes:
            cv2.rectangle(eyes_color, (ex,ey), (ex+ew, ey+eh), (255,0,0), 3)
            cv2.putText(eyes_color, "eyes", (ex, ey - 10),
            cv2.FONT_HERSHEY_COMPLEX, 1.4, (0,0,255), 2)
    
    cv2.imshow("Face detection", frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
