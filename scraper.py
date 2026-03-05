from playwright.sync_api import sync_playwright
from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

profile_url = "https://github.com/shantanujain18"

with sync_playwright() as p:
    
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(profile_url)

    username = page.locator("span.p-nickname").inner_text()
    name = page.locator("span.p-name").inner_text()

    try:
        bio = page.locator(".p-note").inner_text()
    except:
        bio = ""

    followers = page.locator("a[href$='followers'] span").inner_text()
    following = page.locator("a[href$='following'] span").inner_text()
    repositories = page.locator("a[href$='?tab=repositories'] span").first.inner_text()

    data = {
        "username": username,
        "name": name,
        "bio": bio,
        "followers": int(followers),
        "following": int(following),
        "repositories": int(repositories)
    }

    print("Scraped Data:", data)

    supabase.table("github_profiles").insert(data).execute()

    print("Data stored successfully in Supabase")

    browser.close()