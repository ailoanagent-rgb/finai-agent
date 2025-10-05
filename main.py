import os
import time
from utils import generate_post, post_to_facebook

POST_INTERVAL_DAYS = 2
PAGE_ID = os.getenv("FB_PAGE_ID")
ACCESS_TOKEN = os.getenv("FB_ACCESS_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def main():
    print("🤖 FinAI Agent started.")
    while True:
        topic = "kredyty i pożyczki w Polsce 2025"
        post = generate_post(GEMINI_API_KEY, topic)
        success = post_to_facebook(PAGE_ID, ACCESS_TOKEN, post)
        if success:
            print(f"✅ Opublikowano: {post[:60]}...")
        else:
            print("❌ Błąd przy publikacji.")
        time.sleep(POST_INTERVAL_DAYS * 24 * 60 * 60)

if __name__ == "__main__":
    main()
