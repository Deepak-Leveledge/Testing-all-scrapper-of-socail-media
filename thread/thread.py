# import asyncio
# import random
# import csv
# import json
# import os
# import time
# from playwright.async_api import async_playwright

# SESSION_FILE = "insta_session.json"  # Session file (if available)
# THREADS_URL = "https://www.threads.net/"  # Start directly from Threads

# async def random_delay(min_sec=8, max_sec=15):
#     delay = random.uniform(min_sec, max_sec)
#     print(f"⏳ Waiting {delay:.2f} seconds...")
#     await asyncio.sleep(delay)

# async def slow_typing(element, text, delay_range=(0.1, 0.3)):
#     for char in text:
#         await element.type(char)
#         await asyncio.sleep(random.uniform(*delay_range))

# async def fetch_posts(keyword, output_file="filtered_posts.csv"):
#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)  # Headless False to see browser
#         if os.path.exists(SESSION_FILE):
#             print("🔁 Using saved session...")
#             context = await browser.new_context(storage_state=SESSION_FILE)
#         else:
#             print("⚠️ No saved session found. Logging may fail if authentication needed.")
#             context = await browser.new_context()

#         page = await context.new_page()

#         # 1. Open Threads.net directly
#         print("🌐 Opening Threads.net...")
#         await page.goto(THREADS_URL)
#         await random_delay()

#         # 2. Search for the keyword
#         print("🔍 Searching posts for keyword...")

#         try:
#             # ✅ STEP: Click on search icon if available
#             await page.click("svg[aria-label='Search']")
#             await random_delay()
#         except Exception:
#             print("🔎 Search icon not found, trying directly.")

#         search_box = await page.query_selector('input[placeholder="Search"]')
#         await random_delay()

#         if search_box:
#             await search_box.click()
#             await random_delay()
#             await slow_typing(search_box, keyword)
#             await random_delay()
#             await page.keyboard.press('Enter')
#             await random_delay()
#         else:
#             print("❌ Search box not found! Staying on homepage.")

#         await random_delay()

#         # 3. Collect all posts that appear
#         posts_elements = await page.query_selector_all('div[class*="post"]')
#         await random_delay()

#         posts = []
#         for element in posts_elements:
#             try:
#                 text = await element.inner_text()
#                 posts.append(text)
#             except Exception as e:
#                 print(f"⚠️ Error reading post: {e}")
#             await random_delay()

#         # 4. Save posts to CSV
#         with open(output_file, mode='w', newline='', encoding='utf-8') as file:
#             writer = csv.writer(file)
#             writer.writerow(["Post Content"])
#             for post in posts:
#                 writer.writerow([post])

#         print(f"✅ Saved {len(posts)} posts containing '{keyword}' to {output_file}")

#         await browser.close()

# if __name__ == "__main__":
#     keyword = input("🔑 Enter keyword to search in posts: ")
#     asyncio.run(fetch_posts(keyword))


import asyncio
import random
import csv
import json
import os
from playwright.async_api import async_playwright

SESSION_FILE = "insta_session.json"
THREADS_URL = "https://www.threads.net/login"
SCROLL_COUNT = 5
SCROLL_DELAY = 20

# 👤 Define your credentials here
USERNAME = "krish_virgo_23"
PASSWORD = "krish@08"

async def random_delay(min_sec=8, max_sec=15):
    delay = random.uniform(min_sec, max_sec)
    print(f"⏳ Waiting {delay:.2f} seconds...")
    await asyncio.sleep(delay)

async def slow_typing(element, text, delay_range=(0.1, 0.3)):
    for char in text:
        await element.type(char)
        await asyncio.sleep(random.uniform(*delay_range))

async def login(page):
    print("🔐 Logging into Threads (via Instagram)...")
    await page.goto(THREADS_URL)
    await random_delay()

    # Click Instagram login button (span.x1lliihq — update if needed)
    try:
        instagram_button = await page.wait_for_selector("span.x1lliihq", timeout=10000)
        await instagram_button.click()
        await random_delay()
    except Exception as e:
        print(f"⚠️ Could not click Instagram login button: {e}")
        return

    # Wait for login fields on Instagram login page
    username_input = await page.wait_for_selector('input[name="username"]')
    password_input = await page.wait_for_selector('input[name="password"]')
    login_button = await page.wait_for_selector('button[type="submit"]')

    await slow_typing(username_input, USERNAME)
    await random_delay()
    await slow_typing(password_input, PASSWORD)
    await random_delay()

    await login_button.click()
    await random_delay()

async def scroll_page(page, scroll_count=5, scroll_delay=20):
    for i in range(scroll_count):
        print(f"🔃 Scrolling {i+1}/{scroll_count}...")
        await page.mouse.wheel(0, 5000)
        await asyncio.sleep(scroll_delay)

async def fetch_posts(keyword, output_file="filtered_posts.csv"):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)

        if os.path.exists(SESSION_FILE):
            print("🔁 Using saved session...")
            context = await browser.new_context(storage_state=SESSION_FILE)
        else:
            print("🔐 No saved session. Logging in and saving session.")
            context = await browser.new_context()
            page = await context.new_page()
            await login(page)
            await context.storage_state(path=SESSION_FILE)
            print("💾 Session saved.")
            await page.close()

        page = await context.new_page()
        await page.goto("https://www.threads.net/")
        await random_delay()

        print("🔍 Searching posts for keyword...")
        try:
            await page.click("svg[aria-label='Search']")
            await random_delay()
        except Exception:
            print("🔎 Search icon not found.")

        search_box = await page.query_selector('input[placeholder="Search"]')
        await random_delay()

        if search_box:
            await search_box.click()
            await random_delay()
            await slow_typing(search_box, keyword)
            await random_delay()
            await page.keyboard.press('Enter')
            await random_delay()
        else:
            print("❌ Search box not found.")

        await scroll_page(page, scroll_count=SCROLL_COUNT, scroll_delay=SCROLL_DELAY)

        print("📥 Extracting posts from page...")
        posts_elements = await page.query_selector_all('div:has(span)')  # Try general div with spans

        posts = []
        for idx, element in enumerate(posts_elements, start=1):
            try:
                spans = await element.query_selector_all('span')
                username = await spans[0].inner_text() if len(spans) > 0 else "Unknown"
                post_text = await spans[1].inner_text() if len(spans) > 1 else "No text"
                post_time = await spans[2].inner_text() if len(spans) > 2 else "Unknown"

                if keyword.lower() in post_text.lower():
                    print(f"✅ Post {idx}: {username} — {post_time}")
                    posts.append([username, post_text, post_time])
                else:
                    print(f"⛔ Post {idx} skipped (no keyword).")
            except Exception as e:
                print(f"⚠️ Error reading post {idx}: {e}")
            await random_delay()

        print("💾 Saving posts to CSV...")
        with open(output_file, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Username", "Post Text", "Time"])
            for post in posts:
                writer.writerow(post)

        print(f"✅ Done! {len(posts)} posts saved to {output_file}")
        await browser.close()

if __name__ == "__main__":
    keyword = input("🔑 Enter keyword to search in posts: ")
    asyncio.run(fetch_posts(keyword))

