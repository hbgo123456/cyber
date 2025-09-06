import cv2           # ספרייה לקריאת תמונות ועיבוד וידאו
import socket        # ספרייה לתקשורת רשת
import threading     # להרצת חוטים במקביל
import tkinter as tk # ממשק גרפי
import winsound      # לצליל צפצוף

# הגדרת כתובת השרת והפורט
server_ip = '127.0.0.1'
server_port = 5050

# משתנים גלובליים לשיתוף מידע בין threads
last_names_str = ""  # השמות האחרונות שהשרת החזיר
lock = threading.Lock()  # מנע התנגשויות בין threads
running = False          # האם הלולאה הראשית רצה

# פונקציה ששולחת פריים לשרת ומקבלת את שמות האנשים שזוהו
def send_frame_and_get_names(frame, server_ip, server_port):
    global last_names_str
    try:
        _, img_encoded = cv2.imencode('.jpg', frame)  # מקודד את הפריים ל-JPG
        data = img_encoded.tobytes()                  # ממיר לבייטים
        size = len(data).to_bytes(4, 'big')          # שולח 4 בייטים עם הגודל


        with socket.create_connection((server_ip, server_port), timeout=10) as s:
            s.sendall(size + data)                   # שולח את הגודל + התמונה
            response = s.recv(1024).decode('utf-8') # מקבל את השמות מהשרת

        with lock:
            last_names_str = response  # מעדכן את המשתנה הגלובלי
            names = [name.strip() for name in response.split(',') if name.strip()]
            if len(names) >= 2:  # אם יש שני אנשים ומעלה
                winsound.Beep(1000, 150)  # צפצוף
    except Exception as e:
        with lock:
            last_names_str = f"שגיאה: {e}"

# מפעיל thread נפרד כדי לא לחסום את הוידאו
def async_send(frame, server_ip, server_port):
    thread = threading.Thread(target=send_frame_and_get_names, args=(frame, server_ip, server_port))
    thread.start()

# הפונקציה שמריצה את הלקוח
def run_client(server_ip, server_port, camera_url):
    global running, last_names_str, lock
    cap = cv2.VideoCapture(camera_url)  # מתחבר למצלמה/טלפון
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)   # שינוי גודל לפריים קטן
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)      # מקבל תמיד את הפריים הכי עדכני

    frame_count = 0
    last_names_str = ""
    running = True

    while running:
        ret, frame = cap.read()  # קורא פריים מהמצלמה
        if not ret:
            continue

        frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)  # סיבוב 90 מעלות
        display_frame = cv2.resize(frame, (240, 320))       # שינוי גודל להצגה

        frame_count += 1
        if frame_count % 30 == 0:  # כל 30 פריימים שולח לשרת
            async_send(frame.copy(), server_ip, server_port)

        with lock:
            text = last_names_str  # לוקח את התוצאה מהשרת

        # מציג את השם על הפריים
        cv2.putText(display_frame, text, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        cv2.imshow("Client Face Recognition", display_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):  # סגירה עם q
            running = False
            break

    cap.release()
    cv2.destroyAllWindows()

# פונקציה שמתחילה thread של הלקוח
def start_client_thread():
    camera_url = entry.get()  # כתובת מצלמה מהמשתמש
    client_thread = threading.Thread(target=run_client, args=(server_ip, int(server_port), camera_url))
    client_thread.daemon = True
    client_thread.start()

# ממשק Tkinter
root = tk.Tk()
root.title("הגדרת לקוח זיהוי פנים")

tk.Label(root, text="כתובת מצלמה (URL):").pack()
entry = tk.Entry(root)
entry.insert(0, "http://10.100.102.129:4747/video")  # ברירת מחדל לדוגמה
entry.pack()

tk.Button(root, text="התחל", command=start_client_thread).pack()

root.mainloop()