import cv2
from picamera2 import Picamera2

hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
  
picam2 = Picamera2()
picam2.preview_configuration.main.size = (800,800)
picam2.preview_configuration.main.format = "RGB888"
picam2.preview_configuration.align()
picam2.configure("preview")
picam2.start()
frame_count = 0
skip_frame = 20
while True:
    im= picam2.capture_array()
    frame_resized = cv2.resize(im, (640, 480))
    frame_count += 1
    if frame_count % skip_frame ==0:
        regions, _ = hog.detectMultiScale(frame_resized,
                                          winStride=(8, 8),
                                          padding=(16, 16),
                                          scale=1.05)
        for (x, y, w, h) in regions: 
            cv2.rectangle(im, (x, y),
                        (x + w, y + h), 
                        (0, 0, 255), 2)
    cv2.imshow("Camera", frame_resized)
    
    if cv2.waitKey(1)==ord('q'):
        break

cv2.destroyAllWindows()