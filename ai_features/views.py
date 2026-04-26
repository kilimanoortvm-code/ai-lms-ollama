from django.http import JsonResponse
import requests

def ai_chat(request):
    message = request.GET.get('message', '')

    try:
        response = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "llama3.2:latest",
                "prompt": message,
                "stream": False
            },
            timeout=60   # 👈 important (first run is slow)
        )

        print("STATUS:", response.status_code)
        print("RAW:", response.text)

        data = response.json()

        reply = data.get("response")

        if not reply or reply.strip() == "":
            reply = "Model returned empty response"

    except requests.exceptions.Timeout:
        reply = "AI is starting... please wait and try again in a few seconds 😊"

    except Exception as e:
        reply = f"Error: {str(e)}"

    return JsonResponse({"reply": reply})
