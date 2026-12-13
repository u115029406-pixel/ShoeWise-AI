import os
from dotenv import load_dotenv
from google import genai

print("ShoeWise AI：正在初始化...", flush=True)

# 讀取 .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("錯誤：找不到 GEMINI_API_KEY")
    raise SystemExit(1)

try:
    client = genai.Client(api_key=api_key)

    print("API 金鑰已讀取，正在連接 Gemini...", flush=True)

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="請用繁體中文回答：ShoeWise AI 連線成功！"
    )

    print("\nGemini 回覆：")
    print(response.text)

    print("\nGemini API 測試成功！")

except Exception as e:
    print("\nGemini API 發生錯誤：")
    print(type(e).__name__)
    print(str(e))