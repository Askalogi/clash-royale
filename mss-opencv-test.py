import numpy as np 
import cv2 as cv
from mss import mss 
import time 



mon = {'top':300, 'left':500, 'width':600, 'height':600}
sct = mss() 

prev_time = time.time()
frame_count = 0
fps = 0 

while True:
    sct_img = sct.grab(mon)
    frame = np.array(sct_img)
    frame = frame[:,:,:3]

    frame_count+=1

    current_time = time.time()

    if current_time - prev_time >= 0.50:
        fps = frame_count/(current_time-prev_time)
        frame_count = 0
        prev_time = current_time
        print(f"FPS : {fps:.2f}") 


    cv.imshow('test screen',frame )


    if cv.waitKey(1) & 0xff == ord('q'):
        cv.destroyAllWindows()
        break
