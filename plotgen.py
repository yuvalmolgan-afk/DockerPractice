import matplotlib.pyplot as plt
import sys
import random
import os

# קבלת מספר הנקודות משורת הפקודה, או ברירת מחדל של 10
try:
    num_points = int(sys.argv[1])
except (IndexError, ValueError):
    num_points = 10

# יצירת נתונים אקראיים
x = range(num_points)
y = [random.randint(10, 90) for _ in range(num_points)]

# יצירת הגרף
plt.figure(figsize=(10, 6))
plt.plot(x, y, marker='o')
plt.title(f'Graph with {num_points} points')
plt.grid(True)

# וידוא שתיקיית הפלט קיימת
output_dir = "output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# שמירת הגרף
output_path = os.path.join(output_dir, "graph.png")
plt.savefig(output_path)
print(f"Graph saved to {output_path}")