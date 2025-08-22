
# import random
# import time
# import csv
# import re
# from unittest import loader
# import emoji
# from datetime import datetime
# from dotenv import load_dotenv
# import os
# from playwright.sync_api import sync_playwright
# import instaloader



# load_dotenv()

# def clean_bio(bio):
#     bio = re.sub(r'https?://\S+|www\.\S+', '', bio)
#     bio = emoji.replace_emoji(bio, replace='')
#     return bio.strip()

# def extract_contacts(text):
#     # Email regex pattern
#     email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
#     # Phone number regex pattern (covers most common formats)
#     phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
    
#     emails = re.findall(email_pattern, text)
#     phones = re.findall(phone_pattern, text)
    
#     return {
#         'email': ', '.join(emails) if emails else 'not found',
#         'phone': ', '.join(phones) if phones else 'not found'
#     }

# def slow_type(page, selector, text, delay_range=(0.1, 0.3)):
#     """Type slowly like a human."""
#     page.focus(selector)
#     for char in text:
#         page.keyboard.insert_text(char)
#         time.sleep(random.uniform(*delay_range))

# def random_delay(min_sec=8, max_sec=15):
#     """Random delay between actions."""
#     delay = random.uniform(min_sec, max_sec)
#     print(f"⏳ Waiting {delay:.2f} seconds...")
#     time.sleep(delay)

# def long_safe_delay(min_sec=45, max_sec=90):
#     """Longer delay to simulate realistic human pauses"""
#     delay = random.uniform(min_sec, max_sec)
#     print(f"🕒 Long wait to stay under Instagram radar: {delay:.2f} seconds...")
#     time.sleep(delay)

# def break_time(min_sec=300, max_sec=600):  ## break time for 5-10 minutes
#     """Take a long break like a real human after fatigue"""
#     delay = random.uniform(min_sec, max_sec)
#     print(f"🛑 Taking a safe break... resting for {int(delay/60)} minutes.")
#     time.sleep(delay)



# def login_and_save_session():
#     insta_username = os.getenv("IG_USERNAME")
#     password = os.getenv("IG_PASSWORD")

#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)

#         if os.path.exists("insta_session_follow.json"):
#             print("🔁 Using saved session for auto-login...")
#             context = browser.new_context(storage_state="insta_session_follow.json")
#         else:
#             print("🔐 No saved session found. Logging in manually...")
#             context = browser.new_context()
#             page = context.new_page()

#             print("🔐 Logging into Instagram...")
#             page.goto("https://www.instagram.com/accounts/login/")
#             random_delay()

#             slow_type(page, "input[name='username']", insta_username)
#             random_delay()
#             slow_type(page, "input[name='password']", password)
#             random_delay()
#             page.click("button[type='submit']")
#             random_delay()

#             # Handle "Save Info" popup
#             try:
#                 page.click("text=Not Now")
#                 random_delay()
#             except Exception:
#                 pass

#             # ✅ Save the session
#             context.storage_state(path="insta_session_follow.json")
#             print("💾 Session saved successfully!")
#             browser.close()
#             return

#         # If already logged in
#         page = context.new_page()
#         page.goto("https://www.instagram.com/")
#         random_delay(3, 5)
#         print("✅ Logged in using saved session.")
#         browser.close()


# def fetch_following_usernames_with_playwright(target_username):
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         context = browser.new_context(storage_state="insta_session_follow.json")
#         page = context.new_page()

#         print(f"🔎 Navigating to profile: {target_username}")
#         page.goto(f"https://www.instagram.com/{target_username}/")
#         random_delay(5, 8)

#         # Click on the Following button
#         try:
#             print("👆 Moving mouse here and there for human behaviour'...")

#             # Move mouse around the area before clicking
#             page.hover("a[href$='/following/']")
#             page.mouse.move(random.randint(300, 500), random.randint(300, 500), steps=20)
#             time.sleep(random.uniform(1.0, 2.0))

#             print("👆 Clicking on the Following button...")
#             page.click("a[href$='/following/']")
   
#             page.wait_for_selector("div[role='dialog'] div[style*='overflow']")
#             random_delay(4, 6)
#         except Exception as e:
#             print(f"❌ Couldn't open following list: {e}")
#             return

#         # Scrollable container (not <ul>, but its grandparent with overflow)
#         scroll_container = page.locator("div[role='dialog'] div[style*='overflow']")
#         usernames = set()

#         def get_usernames_from_view():
#            links = page.locator("div.x9f619 a[href^='/']")
          
          
#         #    links = page.locator("div[role='dialog'] ul > div > li")

#            count = links.count()
#            print(f"🔍 Found {count} users in current view")
#            for i in range(count):
#                 try:
#                     href = links.nth(i).get_attribute("href")
#                     if href and href.startswith("/") and href.count("/") == 2:
#                     # if href and re.match(r"^/[A-Za-z0-9_.]+/$", href):
#                         username = href.strip("/").split("/")[0]
#                         if username not in usernames:
#                             usernames.add(username)
#                             print(f"📥 Collected: {username}")
#                             time.sleep(random.uniform(0.7, 1.4))
#                 except Exception:
#                     continue
#         # # Initial fetch
#         # get_usernames_from_view()

#         def scroll_and_extract_until_stable():
#             stable_rounds = 0
#             scroll_count = 0
#             max_scrolls = 50  # Scroll up to 50 times max
#             last_user_count = 0
#             while stable_rounds <5 and scroll_count < max_scrolls:
#                 scroll_count += 1
#                 scroll_y = random.randint(500, 1000)
#                 print(f"🔁 Scroll #{scroll_count} by {scroll_y}px...")
#                 # current_count = len(usernames)
#                 # scroll_y = random.randint(600, 1200)
#                 # print(f"🔁 Scrolling by {scroll_y}px...")
#                 page.evaluate(f"""
#                     () => {{
#                         const scrollBox = document.querySelector('div[role="dialog"] div[style*="overflow"]');
#                         if (scrollBox) {{
#                             scrollBox.scrollBy(0, {scroll_y});
#                         }}
                    

#                     }}
#                 """)
#                 # print(f"Scrolling done it now is {current_count}");  

#                 random_delay()
#                 get_usernames_from_view()
#                 if len(usernames) == last_user_count:
#                     stable_rounds += 1
#                 else:
#                     stable_rounds = 0
                

#                 last_user_count = len(usernames)

#         # Start extracting
#         get_usernames_from_view()
#         scroll_and_extract_until_stable()

#         # Save to CSV
#         output_file = "instagram_username_from_following.csv"
#         with open(output_file, mode='w', newline='', encoding='utf-8') as f:
#             writer = csv.writer(f)
#             writer.writerow(["username"])
#             for name in usernames:
#                 writer.writerow([name])

#         print(f"✅ {len(usernames)} usernames saved to {output_file}")
#         browser.close()


# if __name__ == "__main__":
#     login_and_save_session()  # Login to store session
#     fetch_following_usernames_with_playwright("calmya13")





#  # Initial fetch
#         get_usernames_from_view()

#         for i in range(2):  # Scroll 2 times
#             print(f"🔁 Scrolling {i+1}/2 inside dialog...")
#             page.evaluate("""
#                 () => {
#                     const dialog = document.querySelector('div[role="dialog"] div[style*="overflow"]');
#                     if (dialog) {
#                         dialog.parentElement.scrollBy(0, 500);
#                     }
#                 }
#             """)
#             random_delay()
#             get_usernames_from_view()












import random
import time
import csv
import re
from datetime import datetime
import emoji
import os
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv

load_dotenv()

# def clean_bio(bio):
#     bio = re.sub(r'https?://\S+|www\.\S+', '', bio)
#     bio = emoji.replace_emoji(bio, replace='')
#     return bio.strip()

# def extract_contacts(text):
#     # Email regex pattern
#     email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
#     # Phone number regex pattern (covers most common formats)
#     phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
    
#     emails = re.findall(email_pattern, text)
#     phones = re.findall(phone_pattern, text)
    
#     return {
#         'email': ', '.join(emails) if emails else 'not found',
#         'phone': ', '.join(phones) if phones else 'not found'
#     }

def slow_type(page, selector, text, delay_range=(0.1, 0.3)):
    """Type slowly like a human."""
    page.focus(selector)
    for char in text:
        page.keyboard.insert_text(char)
        time.sleep(random.uniform(*delay_range))

def random_delay(min_sec=8, max_sec=15):
    """Random delay between actions."""
    delay = random.uniform(min_sec, max_sec)
    print(f"⏳ Waiting {delay:.2f} seconds...")
    time.sleep(delay)

# def long_safe_delay(min_sec=45, max_sec=90):
#     """Longer delay to simulate realistic human pauses"""
#     delay = random.uniform(min_sec, max_sec)
#     print(f"🕒 Long wait to stay under Instagram radar: {delay:.2f} seconds...")
#     time.sleep(delay)

# def break_time(min_sec=300, max_sec=600):  ## break time for 5-10 minutes
#     """Take a long break like a real human after fatigue"""
#     delay = random.uniform(min_sec, max_sec)
#     print(f"🛑 Taking a safe break... resting for {int(delay/60)} minutes.")
#     time.sleep(delay)

def login_and_save_session():
    insta_username = os.getenv("IG_USERNAME")
    password = os.getenv("IG_PASSWORD")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        if os.path.exists("insta_session_follow.json"):
            print("🔁 Using saved session for auto-login...")
            context = browser.new_context(storage_state="insta_session_follow.json")
        else:
            print("🔐 No saved session found. Logging in manually...")
            context = browser.new_context()
            page = context.new_page()

            print("🔐 Logging into Instagram...")
            page.goto("https://www.instagram.com/accounts/login/")
            random_delay()

            slow_type(page, "input[name='username']", insta_username)
            random_delay()
            slow_type(page, "input[name='password']", password)
            random_delay()
            page.click("button[type='submit']")
            random_delay()

            # Handle "Save Info" popup
            try:
                page.click("text=Not Now")
                random_delay()
            except Exception:
                pass

            # ✅ Save the session
            context.storage_state(path="insta_session_follow.json")
            print("💾 Session saved successfully!")
            browser.close()
            return

        # If already logged in
        page = context.new_page()
        page.goto("https://www.instagram.com/")
        random_delay(3, 5)
        print("✅ Logged in using saved session.")
        browser.close()

def fetch_following_usernames_with_playwright(target_username):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="insta_session_follow.json")
        page = context.new_page()

        print(f"🔎 Navigating to profile: {target_username}")
        page.goto(f"https://www.instagram.com/{target_username}/")
        random_delay(5, 8)

        # Click on the Following button
        try:
            print("👆 Moving mouse here and there for human behaviour...")

            # Move mouse around the area before clicking
            page.hover("a[href$='/following/']")
            page.mouse.move(random.randint(300, 500), random.randint(300, 500), steps=20)
            time.sleep(random.uniform(1.0, 2.0))

            print("👆 Clicking on the Following button...")
            page.click("a[href$='/following/']")
   
            # Wait for the dialog to appear
            print("⏳ Waiting for following dialog to load...")
            page.wait_for_selector("div[role='dialog']", timeout=10000)
            random_delay(4, 6)
        except Exception as e:
            print(f"❌ Couldn't open following list: {e}")
            return

        # Initialize set to store usernames
        usernames = set()
        
        def get_usernames_from_view():
            # Updated selector to target username links in the dialog
            links = page.locator("div[role='dialog'] a[role='link'][tabindex='0'][href^='/']")
            
            count = links.count()
            print(f"🔍 Found {count} users in current view")
            
            for i in range(count):
                try:
                    href = links.nth(i).get_attribute("href")
                    if href and href.startswith("/") and href.count("/") == 2:
                        username = href.strip("/")
                        if username not in usernames:
                            usernames.add(username)
                            print(f"📥 Collected: {username}")



                            ## saving the instaly to temp file in (append mode)
                            with open("temp_username.csv","a",newline="",encoding="utf-8") as temp_file:
                                writer = csv.writer(temp_file)
                                writer.writerow([username])
                except Exception as e:
                    print(f"⚠️ Error extracting username: {str(e)}")
                    continue

          # Function to scroll the dialog and extract usernames
        def scroll_and_extract():
            print("🔄 Starting to scroll and extract usernames...")
            previous_usernames_count = 0
            stable_count = 0
            max_stable_count = 5  # Stop after this many stable scrolls
            scroll_count = 0
            max_scrolls = 50  # Maximum number of scrolls to prevent infinite loops
            
            # Let's first ensure we've captured the initial set of usernames
            get_usernames_from_view()
            print(f"📊 Initial usernames count: {len(usernames)}")
            
            while stable_count < max_stable_count and scroll_count < max_scrolls:
                scroll_count += 1
                print(f"🔄 Scroll attempt #{scroll_count}")
                
                # Direct scrolling using mouse wheel simulation - this works more reliably on Instagram
                try:
                    # First locate the dialog
                    dialog = page.locator("div[role='dialog']").first
                    
                    # Now target the middle of the dialog for scrolling
                    dialog_box = dialog.bounding_box()
                    if dialog_box:
                        # Click in the middle of the dialog to ensure focus
                        page.mouse.click(
                            dialog_box['x'] + dialog_box['width'] / 2,
                            dialog_box['y'] + dialog_box['height'] / 2
                        )
                        
                        # Scroll using the wheel - positive delta scrolls down
                        print("🖱️ Scrolling down using mouse wheel...")
                        page.mouse.wheel(0, random.randint(300, 500))
                        
                        # Alternative approach: use keyboard for scrolling
                        # This can be useful if mouse wheel doesn't work well
                        if scroll_count % 3 == 0:  # Mix up the scrolling methods
                            print("⌨️ Using PAGE_DOWN key...")
                            page.keyboard.press("PageDown")
                except Exception as e:
                    print(f"⚠️ Scrolling error: {str(e)}")
                
                # Wait for new content to load with variable timing
                wait_time = random.uniform(5.0,9.0)
                print(f"⏳ Waiting {wait_time:.2f}s for content to load...")
                time.sleep(wait_time)
                
                # Get usernames after scrolling
                before_count = len(usernames)
                get_usernames_from_view()
                after_count = len(usernames)
                
                new_items = after_count - before_count
                print(f"📊 Found {new_items} new usernames (total: {after_count})")
                
                # Check if we've reached the bottom (no new usernames)
                if new_items == 0:
                    stable_count += 1
                    print(f"⚠️ No new usernames found: {stable_count}/{max_stable_count}")
                else:
                    stable_count = 0  # Reset stable count if we found new items
                
                # Add some human-like randomness to scrolling behavior
                if scroll_count % 4 == 0:
                    rand_pause = random.uniform(5.0, 10.0)
                    print(f"🧍 Taking a human-like pause for {rand_pause:.2f}s...")
                    time.sleep(rand_pause)

            print(f"✅ Completed scrolling with {len(usernames)} total usernames collected")

        # Start the extraction process
        scroll_and_extract()

        # Save to CSV
        output_file = f"instagram_following_{target_username}.csv"
        with open(output_file, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["username"])
            for name in usernames:
                writer.writerow([name])

        print(f"✅ {len(usernames)} usernames saved to {output_file}")

        try:
            os.remove("temp_username.csv")
            print("🗑️ Temporary file deleted.")
        except FileNotFoundError as e:
            print(f"⚠️ Temporary file not found: {str(e)}")
        browser.close()
if __name__ == "__main__":
    login_and_save_session()  # Login to store session
    
    # You can change the target username here
    target_account = "calmya13"
    fetch_following_usernames_with_playwright(target_account)







