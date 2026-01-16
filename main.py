# # main.py
# # הקובץ הראשי שמריץ את האפליקציה

# import os
# from dotenv import load_dotenv
# from openai import OpenAI
# import gradio as gr
# from prompts import CURRENT_PROMPT

# # טעינת המפתח מקובץ .env
# load_dotenv()

# # יצירת לקוח OpenAI
# client = OpenAI(
#     api_key=os.getenv("OPENAI_API_KEY")
# )


# def translate_to_command(user_input: str) -> str:
#     """
#     הפונקציה המרכזית: מקבלת הוראה בעברית ומחזירה פקודת CMD
    
#     Args:
#         user_input: ההוראה בשפה טבעית (עברית)
    
#     Returns:
#         פקודת CMD/PowerShell
#     """
    
#     try:
#         # קריאה למודל GPT
#         response = client.chat.completions.create(
#             model="gpt-4o-mini",  # מודל חזק וחסכוני
#             max_tokens=200,  # מספיק לפקודה קצרה
#             temperature=0,  # תשובות דטרמיניסטיות
#             messages=[
#                 {
#                     "role": "system",
#                     "content": CURRENT_PROMPT  # הפרומפט שהגדרנו
#                 },
#                 {
#                     "role": "user",
#                     "content": user_input
#                 }
#             ]
#         )
        
#         # שליפת התשובה מהמודל
#         command = response.choices[0].message.content.strip()
#         return command
        
#     except Exception as e:
#         return f"❌ שגיאה: {str(e)}"


# # יצירת ממשק Gradio
# def create_interface():
#     """
#     יוצר את הממשק הגרפי לבדיקות
#     """
    
#     with gr.Blocks(title="CLI Agent - מתרגם לפקודות טרמינל") as demo:
#         gr.Markdown("# 🤖 CLI Agent")
#         gr.Markdown("### תרגום הוראות בעברית לפקודות Windows")
        
#         with gr.Row():
#             with gr.Column():
#                 # קלט: הוראה בעברית
#                 user_input = gr.Textbox(
#                     label="הוראה בשפה טבעית",
#                     placeholder='לדוגמה: "מה כתובת האייפי שלי"',
#                     lines=3
#                 )
                
#                 submit_btn = gr.Button("🔄 תרגם לפקודה", variant="primary")
            
#             with gr.Column():
#                 # פלט: הפקודה
#                 output = gr.Textbox(
#                     label="פקודת CMD/PowerShell",
#                     lines=3,
#                     interactive=False
#                 )
        
#         # חיבור הכפתור לפונקציה
#         submit_btn.click(
#             fn=translate_to_command,
#             inputs=user_input,
#             outputs=output
#         )
        
#         # דוגמאות מהירות
#         gr.Examples(
#             examples=[
#                 ["מה כתובת ה-IP שלי"],
#                 ["הצג רשימת קבצים"],
#                 ["מחק קבצים עם סיומת .tmp"],
#                 ["איזה תהליכים רצים במערכת"],
#             ],
#             inputs=user_input
#         )
    
#     return demo


# # הרצת האפליקציה
# if __name__ == "__main__":
#     demo = create_interface()
#     demo.launch(
#         share=False,  # אם רוצה קישור ציבורי זמני, שני ל-True
#         server_name="127.0.0.1",
#         server_port=7860
#     )
    
#     print("\n✅ האפליקציה רצה!")
#     print("🌐 פתחי דפדפן בכתובת: http://127.0.0.1:7860")
#     print("⏹️  לעצירה: לחצי Ctrl+C")



# main.py
# main.py
import os
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr
import docker
from prompts import CURRENT_PROMPT

# טעינת המפתח מקובץ .env
load_dotenv()

# יצירת לקוח OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# יצירת לקוח Docker
docker_client = docker.from_env()

# נתיב תיקיית הפרויקט שלך
LOCAL_PROJECT_DIR = r"C:\Users\user1\Desktop\שנה ב\cli-agent"

# פונקציית תרגום הוראה לפקודה
def translate_to_command(user_input: str) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            max_tokens=200,
            temperature=0,
            messages=[
                {"role": "system", "content": CURRENT_PROMPT},
                {"role": "user", "content": user_input}
            ]
        )
        command = response.choices[0].message.content.strip()
        return command
    except Exception as e:
        return f"❌ שגיאה: {str(e)}"

# פונקציית הרצת פקודה ב-sandbox (Docker)
def run_command_in_sandbox(command: str) -> str:
    """
    מריצה פקודה בתוך sandbox מוגן (Docker) בתוך תיקיית הפרויקט בלבד.
    """
    try:
        container = docker_client.containers.run(
            image="python:3.12-slim",  # דוגמה לתמונה קלה
            command="sleep 60",         # container רץ ברקע
            detach=True,
            working_dir="/workspace",
            volumes={LOCAL_PROJECT_DIR: {"bind": "/workspace", "mode": "rw"}},
        )

        result = container.exec_run(command)
        container.stop()
        container.remove()

        if isinstance(result, tuple):
            output_bytes = result[1]
        else:
            output_bytes = getattr(result, "output", b"")

        return output_bytes.decode("utf-8").strip()

    except Exception as e:
        return f"❌ שגיאה בהרצת פקודה ב-sandbox: {str(e)}"

# שילוב תרגום והרצה בסנדבוקס
def translate_and_run_in_sandbox(user_input: str):
    command = translate_to_command(user_input)
    output = run_command_in_sandbox(command)
    return command, output

# ממשק גרידיו
def create_interface():
    with gr.Blocks(title="CLI Agent - מתרגם לפקודות טרמינל") as demo:
        gr.Markdown("# 🤖 CLI Agent")
        gr.Markdown("### תרגום הוראות בעברית לפקודות Windows")

        with gr.Row():
            with gr.Column():
                user_input = gr.Textbox(
                    label="הוראה בשפה טבעית",
                    placeholder='לדוגמה: "מה כתובת האייפי שלי"',
                    lines=3
                )
                submit_btn = gr.Button("🔄 תרגם לפקודה", variant="primary")
                sandbox_btn = gr.Button("⚡ הרץ ב-Sandbox", variant="secondary")

            with gr.Column():
                output = gr.Textbox(label="פקודת CMD/PowerShell", lines=3, interactive=False)
                sandbox_output = gr.Textbox(label="פלט מה-Sandbox", lines=5, interactive=False)

        submit_btn.click(fn=translate_to_command, inputs=user_input, outputs=output)
        sandbox_btn.click(fn=translate_and_run_in_sandbox, inputs=user_input, outputs=[output, sandbox_output])

        gr.Examples(
            examples=[
                ["מה כתובת ה-IP שלי"],
                ["הצג רשימת קבצים"],
                ["מחק קבצים עם סיומת .tmp"],
                ["איזה תהליכים רצים במערכת"],
            ],
            inputs=user_input
        )

    return demo

if __name__ == "__main__":
    demo = create_interface()
    demo.launch(share=False, server_name="127.0.0.1", server_port=7860)
    print("\n✅ האפליקציה רצה!")
    print("🌐 פתחי דפדפן בכתובת: http://127.0.0.1:7860")
    print("⏹️  לעצירה: לחצי Ctrl+C")
