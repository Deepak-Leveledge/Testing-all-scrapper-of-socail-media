


from playwright.sync_api import sync_playwright
import time
import pandas as pd
from datetime import datetime
import os
import re

COOKIES_FILE = "linkedin_cookies.json"

def save_cookies(context):
    cookies = context.cookies()
    with open(COOKIES_FILE, "w") as f:
        import json
        json.dump(cookies, f)
    print("✅ Cookies saved successfully!")

def load_cookies_if_exist(context):
    import json
    import os
    if os.path.exists(COOKIES_FILE):
        with open(COOKIES_FILE, "r") as f:
            cookies = json.load(f)
            context.add_cookies(cookies)
        print("✅ Cookies loaded successfully!")
        return True
    return False

def extract_email_from_post(text):
    match=  re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return match.group(0) if match else "Not Found"


def extract_phone(text):
    match = re.search(r"(\+?\d{1,3}[\s\-]?)?(\(?\d{3,5}\)?[\s\-]?)?\d{3,5}[\s\-]?\d{4,5}", text)
    return match.group(0) if match else "Not Found"


def linkedin_login_and_search(email, password, keyword):
    data = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False , slow_mo=300)  # headless=True for no GUI
        context = browser.new_context()  # ✅ FIXED: context defined
        page = browser.new_page()
        
         # STEP 1: Try Loading Cookies
        if load_cookies_if_exist(context):
          page = context.new_page()
          page.goto("https://www.linkedin.com/feed", timeout=90000, wait_until="domcontentloaded")
          time.sleep(5)
          if "feed" in page.url:
             print("✅ Logged in using cookies!")
          else:
            print("⚠️ Cookies expired or invalid, falling back to login...")
            page.goto("https://www.linkedin.com/login")
            page.fill("input#username", email)
            page.fill("input#password", password)
            page.click("button[type=submit]")
            time.sleep(5)
            save_cookies(context)
        else:
        # STEP 2: Manual Login and Save Cookies
        
          page = context.new_page()
          page.goto("https://www.linkedin.com/login")
          page.fill("input#username", email)
          page.fill("input#password", password)
          page.click("button[type=submit]")
          time.sleep(5)
          save_cookies(context)



        # step 2 Go to linkdine search bar 
        search_selector = "input[placeholder='Search']"
        page.wait_for_selector(search_selector)
        page.click(search_selector)

        # step 3:-  Type the kayword slowly (like human is writeing some thing )
        page.keyboard.type(keyword ,delay=150)  # type with delay

        #step 4 :-  click on the search button or press enter 
        page.keyboard.press("Enter")

        # step 5 :- wait for the search to load on the page 
        page.wait_for_timeout(10000)

        print("🔎 Searching for:", keyword)

        print("New URL after search:", page.url)


        time.sleep(10)  # wait for page load


        try:
            page.click("button:has-text('Posts')")
            print("✅ Clicked on 'Posts' tab")
            time.sleep(2)
        except Exception as e:
            print("⚠️ Couldn't click 'Posts' tab:", e)


        # ✅ STEP 3: Click 'Sort by' > 'Latest'
        try:
            page.click("button:has-text('Sort by')")
            print("✅ Clicked 'Sort by' filter")
            time.sleep(1)
            page.click("span:has-text('Latest')")
            print("✅ Selected 'Latest'")
            time.sleep(1)
            page.click("span:has-text('Show results')")
            print("clicked 'Show results' button")
            time.sleep(2)
        except Exception as e:
            print("⚠️ Couldn't apply 'Latest' filter:", e)

        # ✅ STEP 4: Click 'Date posted' > 'Past 24 hours'
        try:
            page.click("button:has-text('Date posted')")
            print("✅ Clicked 'Date Posted' filter")
            time.sleep(2)

            page.click("span:has-text('Past 24 hours')")
            print("✅ Selected 'Past 24 hours'")
        except Exception as e:
            print("⚠️ Couldn't apply 'Past 24 hours' filter:", e)
        try:

            time.sleep(2)
            page.click("span:has-text('Show results')")
            print("clicked 'Show results' button")
            time.sleep(2)
        except Exception as e:
            print("⚠️ Couldn't apply 'Show results' filter:", e)

        # ✅ STEP 5: Scroll and Extract Logic
        print("🔎 Starting scrolling & scraping...")
        all_posts = []
        max_scrolls = 10
        scroll_delay = 4

        for scroll_count in range(max_scrolls):
            print(f"🔄 Scrolling {scroll_count+1}/{max_scrolls}")
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(scroll_delay)

            # Check and click "Load more results" if available
            try:
                load_more_button = page.query_selector("button:has-text('Load more results')")
                if load_more_button:
                    print("🟢 Clicking 'Load more results'")
                    load_more_button.click()
                    time.sleep(3)
            except Exception as e:
                print("⚠️ Load more button issue:", e)






       # Extract post texts
            posts = page.query_selector_all(".update-components-text")
            for idx, post in enumerate(posts):
                try:
                    post_text = post.inner_text().strip()
                    if post_text:
                        all_posts.append(post_text)
                except Exception as e:
                    print(f"❌ Error reading post {idx+1}: {e}")

        print(f"✅ Collected {len(all_posts)} posts")

        # ✅ Save to CSV
        for idx, post_text in enumerate(all_posts):
            data.append({
                "Keyword": keyword,
                "Post Number": idx + 1,
                "Post Text": post_text,
                "Phone Number": extract_phone(post_text),
                "Email": extract_email_from_post(post_text),
                "Scraped At": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

        browser.close()

     # 4. Save or Append to CSV
        if data:
            df = pd.DataFrame(data)
            file_path = "linkdine_data.csv"

            if os.path.isfile(file_path):
                try:
                    df_existing = pd.read_csv(file_path)
                except pd.errors.EmptyDataError:
                    df_existing = pd.DataFrame()

                df_combined = pd.concat([df_existing, df], ignore_index=True)
                df_combined.drop_duplicates(subset=["Post Text"], inplace=True)
                df_combined.to_csv(file_path, index=False)
                print(f"✅ Appended {len(df)} rows to existing data.csv (Total now: {len(df_combined)} rows)")
            else:
                df.to_csv(file_path, index=False)
                print(f"✅ Created new linkdine_data.csv with {len(df)} rows")
        else:
            print("⚠️ No data scraped. Nothing to save.")

   

# Example Run
linkedin_login_and_search("deepakleveledge@gmail.com", "deepu@86d", "Hiring for AIML Engineer")



  