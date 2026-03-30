import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

img = cv2.imread('rostos.jpg')
gray = cv2.cvtColor (img, cv2.COLOR_BGR2RGB)

faces = face_cascade.detectMultiScale (
    gray,
    scaleFactor=1.05,
    minNeighbors=2,
    minSize=(20, 20)
)

for (x,y,w,h) in faces:
    cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)

print(f"{len(faces)} rostos detectados")
    
cv2.imshow('Detectacao de Faces', img)
cv2.waitKey(0)
cv2.destroyAllWindows()