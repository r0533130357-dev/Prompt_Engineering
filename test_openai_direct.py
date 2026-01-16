import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print(f"🔑 מפתח: {api_key[:20]}...")

try:
    client = OpenAI(api_key=api_key)
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "say hi"}],
        max_tokens=10
    )
    
    print("✅ המפתח עובד!")
    print(f"תשובה: {response.choices[0].message.content}")
    
except Exception as e:
    print(f"❌ שגיאה: {e}")