import requests
import google.generativeai as genai

def generate_post(api_key, topic):
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = f"Napisz ciekawy post w języku polskim o temacie: {topic}. Użyj prostego języka i wezwania do działania."
    response = model.generate_content(prompt)
    return response.text.strip()

def post_to_facebook(page_id, access_token, message):
    url = f"https://graph.facebook.com/{page_id}/feed"
    params = {"message": message, "access_token": access_token}
    response = requests.post(url, data=params)
    return response.status_code == 200
