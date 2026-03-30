from langchain_google_genai import ChatGoogleGenerativeAI
try:
    ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key="dummy", convert_system_message_to_human=True)
    print("SUCCESS")
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {str(e)}")
