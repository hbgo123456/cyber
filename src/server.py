import socket        # ספרייה לתקשורת רשת
import threading     # להרצת חוטים במקביל
import cv2           # ספרייה לעיבוד תמונה
import numpy as np   # ספרייה לחישובים על מערכים
import face_recognition  # ספרייה לזיהוי פנים
import os            # לגישה לקבצים ותיקיות
import winsound      # לצליל צפצוף
from datetime import datetime  # בשביל לוג עם תאריך ושעה,

# תיקייה שבה שמורים פרצופים מוכרים
KNOWN_FACES_DIR = "known_faces"

# פונקציה שמטענת את כל הפרצופים המוכרים
def load_known_faces():
    encodings = []  # רשימה של קידודי פנים
    names = []      # רשימה של שמות האנשים

    for file in os.listdir(KNOWN_FACES_DIR):  # עובר על כל הקבצים בתיקייה
        if file.lower().endswith(('.jpg', '.jpeg', '.png')):  # אם זה תמונה
            path = os.path.join(KNOWN_FACES_DIR, file)  # נתיב מלא לתמונה
            image = face_recognition.load_image_file(path)  # טוען את התמונה
            face_enc = face_recognition.face_encodings(image)  # מחשב קידוד פנים
            if face_enc:  # אם נמצאו פנים בתמונה
                encodings.append(face_enc[0])  # לוקח את הפנים הראשונים
                names.append(os.path.splitext(file)[0])  # שם בלי סיומת

    print(f"Loaded {len(names)} known faces.")  # מדפיס כמה פרצופים טענו
    return encodings, names

# טוען את כל הפרצופים המוכרים
known_face_encodings, known_face_names = load_known_faces()

# הגדרת השרת
HOST = '0.0.0.0'  # השרת מאזין על כל כתובות ה-IP
PORT = 5050       # פורט ההאזנה

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # יוצר סוקט TCP
server_socket.bind((HOST, PORT))  # קושר ל-IP ולפורט
server_socket.listen(5)           # מאזין, עד 5 חיבורים במקביל
print(f"Server listening on {HOST}:{PORT}")

# פונקציה שמטפלת בכל חיבור מלקוח
def handle_client(conn, addr):
    print(f"[NEW CLIENT] {addr} מחובר")
    try:
        while True:
            # מקבל את אורך התמונה (4 בייטים)
            data = conn.recv(4)
            if not data:
                break
            length = int.from_bytes(data, byteorder='big')

            # מקבל את התמונה עצמה בבייטים
            img_data = b""
            while len(img_data) < length:
                packet = conn.recv(4096)
                if not packet:
                    break
                img_data += packet

            # ממיר לבייטים ל-numpy array ואז לתמונה OpenCV
            np_data = np.frombuffer(img_data, np.uint8)
            frame = cv2.imdecode(np_data, cv2.IMREAD_COLOR)

            # ממיר ל-RGB עבור face_recognition
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # מזהה מיקום פנים וקידודי פנים
            face_locations = face_recognition.face_locations(rgb_frame)
            face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

            recognized_faces = []  # רשימה של שמות האנשים שהתגלו

            for face_encoding, face_location in zip(face_encodings, face_locations):
                matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
                name = "Unknown"  # ברירת מחדל – לא ידוע

                if True in matches:
                    first_match_index = matches.index(True)
                    name = known_face_names[first_match_index]

                    # כותב ללוג את השם עם תאריך ושעה
                    with open("log.txt", "a", encoding="utf-8") as log_file:
                        log_file.write(f"{datetime.now()} - {name} זוהה\n")

                recognized_faces.append(name)

                # ציור מסגרת סביב הפנים
                top, right, bottom, left = face_location
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

            # צפצוף אם יש לפחות שני אנשים מוכרים
            if len([n for n in recognized_faces if n != "Unknown"]) >= 2:
                winsound.Beep(1000, 300)

    except Exception as e:
        print(f"שגיאה בלקוח {addr}: {e}")
    finally:
        conn.close()
        print(f"[DISCONNECTED] {addr} התנתק")
        cv2.destroyAllWindows()

# לולאה ראשית – מאזינה לחיבורים חדשים
while True:
    conn, addr = server_socket.accept()  # מחכה לחיבור חדש
    print(f"[NEW CONNECTION] {addr} connected.")

    # מפעיל thread חדש לכל לקוח
    client_thread = threading.Thread(target=handle_client, args=(conn, addr))
    client_thread.start()

    print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")