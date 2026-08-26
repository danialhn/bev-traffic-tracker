import cv2

VIDEO_PATH = "data/input_video.mp4"
points = []

def click_event(event, x, y, flags, params):
    global frame
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append([x, y])
        print(f"نقطه {len(points)} ثبت شد: [{x}, {y}]")
        cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)
        
        if len(points) > 1:
            cv2.line(frame, tuple(points[-2]), tuple(points[-1]), (0, 255, 0), 2)
            
        if len(points) == 4:
            cv2.line(frame, tuple(points[3]), tuple(points[0]), (0, 255, 0), 2)
            print("\n" + "="*35)
            print("۴ نقطه با موفقیت ثبت شد:")
            print(f"SOURCE_POLYGON = {points}")
            print("="*35)
            print("حالا کلید 'q' را روی کیبورد بزن تا پنجره بسته شود.")
            
        cv2.imshow("Calibration Window", frame)

cap = cv2.VideoCapture(VIDEO_PATH)
ret, frame = cap.read()
cap.release()

if not ret:
    print("خطا: ویدیو باز نشد! بررسی کنید که ویدیو در پوشه data دانلود شده باشد.")
    exit()

cv2.imshow("Calibration Window", frame)
cv2.setMouseCallback("Calibration Window", click_event)

print("روی ۴ گوشه یک مستطیل روی سطح جاده به این ترتیب کلیک کن:")
print("۱: بالا-چپ | ۲: بالا-راست | ۳: پایین-راست | ۴: پایین-چپ")

cv2.waitKey(0)
cv2.destroyAllWindows()