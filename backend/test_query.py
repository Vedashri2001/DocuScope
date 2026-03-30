import requests
try:
    resp = requests.post("http://localhost:8000/api/v1/query/?api_key=dummy", json={"query": "hello", "model": "gemini-1.5-flash"})
    print(resp.status_code, resp.text)
except Exception as e:
    print(e)
