# שימוש בתמונת בסיס של פייתון
FROM python:3.9-slim

# הגדרת תיקיית עבודה
WORKDIR /app

# התקנת ספריית הציור
RUN pip install matplotlib

# העתקת קובץ הסקריפט לתוך הקונטיינר
COPY plotgen.py .

# הגדרת הפקודה שתרוץ כשהקונטיינר עולה
ENTRYPOINT ["python", "plotgen.py"]