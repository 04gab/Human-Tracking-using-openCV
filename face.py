import cv2
from picamera2 import Picamera2, Preview
from time import sleep

picam2 = Picamera2()
picam2.start_preview(Preview.QTGL)
while True:
    picam2.start()
    close = input("press q to quit: ")
    if close == "q":
        break
picam2.close()
print("done")