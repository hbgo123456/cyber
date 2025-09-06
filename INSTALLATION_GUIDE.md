# מדריך התקנה מפורט - מערכת זיהוי פנים

## דרישות מערכת

### חומרה מינימלית:
- **מעבד**: Intel i3 או AMD Ryzen 3 (מומלץ i5 ומעלה)
- **זיכרון**: 4GB RAM (מומלץ 8GB)
- **אחסון**: 2GB מקום פנוי
- **מצלמה**: מצלמת אינטרנט או טלפון חכם
- **רשת**: חיבור WiFi או Ethernet

### מערכת הפעלה:
- Windows 10/11 (64-bit)
- Python 3.8 או גרסה חדשה יותר

## התקנה שלב אחר שלב

### שלב 1: התקנת Python

1. **הורדת Python:**
   - לך לאתר https://python.org/downloads/
   - הורד את הגרסה האחרונה של Python 3.x
   - בחר "Windows installer (64-bit)"

2. **התקנה:**
   - הפעל את קובץ ההתקנה
   - **חשוב**: סמן ✅ "Add Python to PATH"
   - בחר "Install Now"
   - המתין לסיום ההתקנה

3. **אימות ההתקנה:**
   - פתח Command Prompt (cmd)
   - הקלד: `python --version`
   - וודא שמוצגת גרסת Python 3.8 או חדשה יותר

### שלב 2: התקנת Visual Studio Build Tools (נדרש ל-face_recognition)

1. **הורדה:**
   - לך לאתר: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - הורד את "Build Tools for Visual Studio 2022"

2. **התקנה:**
   - הפעל את קובץ ההתקנה
   - בחר "C++ build tools"
   - וודא שכל התלויות מסומנות
   - לחץ "Install"

### שלב 3: התקנת הספריות

פתח Command Prompt כמנהל (Run as Administrator) והקלד:

```bash
# עדכון pip
python -m pip install --upgrade pip

# התקנת ספריות בסיסיות
pip install numpy
pip install opencv-python
pip install Pillow

# התקנת cmake (נדרש ל-dlib)
pip install cmake

# התקנת dlib
pip install dlib

# התקנת face_recognition
pip install face_recognition
```

### שלב 4: אימות ההתקנה

צור קובץ בדיקה בשם `test_installation.py`:

```python
import cv2
import numpy as np
import face_recognition
import os

print("בדיקת התקנה...")

# בדיקת OpenCV
print(f"OpenCV version: {cv2.__version__}")

# בדיקת NumPy
print(f"NumPy version: {np.__version__}")

# בדיקת face_recognition
print("face_recognition מותקן בהצלחה!")

print("כל הספריות מותקנות בהצלחה!")
```

הפעל את הקובץ:
```bash
python test_installation.py
```

### שלב 5: הכנת תיקיית הפרויקט

1. **יצירת תיקייה:**
   ```bash
   mkdir face_recognition_project
   cd face_recognition_project
   ```

2. **העתקת קבצים:**
   - העתק את `server.py` ו-`client.py` לתיקייה
   - צור תיקייה בשם `known_faces`

3. **מבנה התיקייה:**
   ```
   face_recognition_project/
   ├── server.py
   ├── client.py
   ├── known_faces/
   └── test_installation.py
   ```

## הגדרת תמונות הפנים

### הכנת תמונות איכותיות:

1. **דרישות לתמונות:**
   - פורמט: JPG, JPEG, PNG
   - רזולוציה: לפחות 200x200 פיקסלים
   - איכות: ברור וחד
   - תאורה: טובה ומוארת

2. **טיפים לצילום:**
   - פנים מלאות ומוארות
   - רקע פשוט
   - זווית ישרה לפנים
   - הבעה ניטרלית

3. **שמירת התמונות:**
   - שמור כל תמונה עם השם של האדם
   - דוגמאות: "יוסי.jpg", "שרה.png", "דוד.jpeg"
   - הוסף את התמונות לתיקיית `known_faces`

### דוגמה למבנה:
```
known_faces/
├── יוסי.jpg
├── שרה.png
├── דוד.jpeg
└── מיכל.jpg
```

## הגדרת מצלמה

### אפשרות 1: מצלמת אינטרנט מקומית
- כתובת: `0`
- וודא שהמצלמה מחוברת ולא בשימוש

### אפשרות 2: טלפון חכם
1. **התקנת אפליקציה:**
   - התקן "IP Webcam" מהחנות
   - הפעל את האפליקציה
   - לחץ "Start server"

2. **חיבור לרשת:**
   - וודא שהטלפון והמחשב באותה רשת WiFi
   - מצא את כתובת ה-IP של הטלפון
   - כתובת: `http://[IP]:4747/video`

### אפשרות 3: מצלמת IP
- כתובת: `http://[IP_ADDRESS]/video`
- וודא שהמצלמה מחוברת לרשת

## הפעלה ראשונית

### הפעלת השרת:
```bash
cd face_recognition_project
python server.py
```

**הודעות צפויות:**
```
Loaded X known faces.
Server listening on 0.0.0.0:5050
```

### הפעלת הלקוח:
```bash
python client.py
```

**צעדים:**
1. הכנס כתובת מצלמה
2. לחץ "התחל"
3. חלון וידאו ייפתח

## פתרון בעיות נפוצות

### בעיה: "Microsoft Visual C++ 14.0 is required"
**פתרון:**
```bash
# התקן Visual Studio Build Tools
# או השתמש ב-Anaconda
conda install -c conda-forge dlib
```

### בעיה: "No module named 'cv2'"
**פתרון:**
```bash
pip install opencv-python
```

### בעיה: "No module named 'face_recognition'"
**פתרון:**
```bash
pip install face_recognition
```

### בעיה: "Permission denied"
**פתרון:**
- הפעל Command Prompt כמנהל
- או השתמש ב-Anaconda Prompt

### בעיה: מצלמה לא עובדת
**פתרון:**
1. בדוק שהמצלמה מחוברת
2. נסה כתובת אחרת
3. סגור תוכנות אחרות שמשתמשות במצלמה

### בעיה: זיהוי לא מדויק
**פתרון:**
1. הוסף תמונות איכותיות יותר
2. וודא שהתאורה טובה
3. התאם את זווית המצלמה

## בדיקות איכות

### בדיקה 1: זיהוי פנים בסיסי
1. הפעל את המערכת
2. עמד מול המצלמה
3. וודא שהמערכת מזהה אותך

### בדיקה 2: זיהוי מרובה פנים
1. הזמן חבר
2. עמדו יחד מול המצלמה
3. וודא שהמערכת מזהה את שניכם

### בדיקה 3: התראות
1. וודא שמופיע צפצוף כאשר מזוהים 2+ אנשים
2. בדוק שקובץ הלוג נוצר

## תחזוקה שוטפת

### עדכון ספריות:
```bash
pip install --upgrade opencv-python face_recognition numpy
```

### ניקוי קבצים:
- מחק תמונות ישנות מ-`known_faces`
- נקה את `log.txt` מעת לעת

### גיבוי:
- גבה את תיקיית `known_faces`
- שמור עותק של הקוד

## תמיכה טכנית

אם נתקלת בבעיות:
1. בדוק את מדריך פתרון הבעיות
2. עיין בתיעוד הטכני
3. פנה למורה המקצועי
4. חפש פתרונות באינטרנט

---
**מדריך זה נכתב עבור פרויקט הגמר במחשבים - סייבר**
