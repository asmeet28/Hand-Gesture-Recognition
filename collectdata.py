import os
import cv2

cap = cv2.VideoCapture(0)
directory = 'Images'

for folder in ['A', 'B', 'C']:
    os.makedirs(os.path.join(directory, folder), exist_ok=True)

while True:
    _, frame = cap.read()

    count = {
        'a': len(os.listdir(os.path.join(directory, "A"))),
        'b': len(os.listdir(os.path.join(directory, "B"))),
        'c': len(os.listdir(os.path.join(directory, "C"))),
    }

    cv2.rectangle(frame, (0, 40), (300, 400), (255, 255, 255), 2)
    cv2.imshow("data", frame)
    cv2.imshow("ROI", frame[40:400, 0:300])
    roi = frame[40:400, 0:300]

    key = cv2.waitKey(10) & 0xFF
    if key == ord('a'):
        cv2.imwrite(os.path.join(directory, 'A', f"{count['a']}.png"), roi)
    elif key == ord('b'):
        cv2.imwrite(os.path.join(directory, 'B', f"{count['b']}.png"), roi)
    elif key == ord('c'):
        cv2.imwrite(os.path.join(directory, 'C', f"{count['c']}.png"), roi)
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
