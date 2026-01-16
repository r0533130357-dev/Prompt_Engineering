import docker
import os

# 1️⃣ קישור לתיקייה המקומית שלך
LOCAL_PROJECT_DIR = r"C:\Users\user1\Desktop\שנה ב\cli-agent"

# 2️⃣ יצירת לקוח Docker
docker_client = docker.from_env()

# 3️⃣ יצירת קונטיינר זמני לבדיקה
container = docker_client.containers.run(
    image="python:3.12-slim",  # כאן שם התמונה שלך
    command="sleep 60",         # הקונטיינר יחיה 60 שניות לצורך בדיקה
    volumes={LOCAL_PROJECT_DIR: {"bind": "/workspace", "mode": "rw"}},
    working_dir="/workspace",
    detach=True
)

print("✅ הקונטיינר נוצר ומחובר לתיקייה:", LOCAL_PROJECT_DIR)

# 4️⃣ הרצת פקודות פשוטות
def run_command(command: str):
    result = container.exec_run(command)
    # תמיכה בשתי גרסאות: tuple או object
    output_bytes = result[1] if isinstance(result, tuple) else getattr(result, "output", b"")
    return output_bytes.decode("utf-8").strip()

# בדיקה: הצגת תוכן התיקייה
print("\n📂 תוכן התיקייה /workspace:")
print(run_command("ls"))  # או "dir" אם Windows container

# בדיקה: פקודה פשוטה
print("\n💬 פקודת בדיקה echo:")
print(run_command("echo Hello Sandbox"))

# 5️⃣ סגירת הקונטיינר אחרי הבדיקה
container.stop()
container.remove()
print("\n🛑 הקונטיינר נסגר בהצלחה")
