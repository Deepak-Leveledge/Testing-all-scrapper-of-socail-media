import random
import time
import csv
import re
import os
import pandas as pd
from datetime import datetime
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import instaloader


# All the necessary import above 

# Load environment variables
load_dotenv()

# ====================== PART 1: CONFIGURATION ======================

# Instagram credentials
IG_USERNAME = os.getenv("IG_USERNAME")
IG_PASSWORD = os.getenv("IG_PASSWORD")
# if not IG_USERNAME or not IG_PASSWORD:
#     print("⚠️ Warning: Instagram credentials not found in environment variables")
#     IG_USERNAME = "krish_virgo_23"  # Fallback to hardcoded values
#     IG_PASSWORD = "krish@08"

# Files and paths
SESSION_FILE = f"{IG_USERNAME}.session"
PLAYWRIGHT_SESSION = "insta_session_follow.json"
TEMP_USERNAME_FILE = "temp_username.csv"
USERNAMES_FILE = "usernames.txt"
PROFILES_CSV = "instagram_profiles.csv"
PROFILES_EXCEL = "instagram_profiles.xlsx"
FAILED_PROFILES = "failed_profiles.txt"

# Delay settings for username collection
USERNAME_DELAY_RANGE = (0.1, 0.3)  # For typing
ACTION_DELAY_RANGE = (8, 15)  # For random waits between actions
SCROLL_WAIT_RANGE = (5.0, 9.0)  # For waiting after scrolling

# Delay settings for profile scraping
PROFILE_DELAY_RANGE = (20, 25)  # Seconds between profile fetches
BREAK_EVERY = 5  # Take a break after this many profiles
BREAK_DURATION = (120, 180)  # Break duration in seconds

# ====================== PART 2: HELPER FUNCTIONS ======================

def slow_type(page, selector, text, delay_range=USERNAME_DELAY_RANGE):
    """Type slowly like a human."""
    page.focus(selector)
    for char in text:
        page.keyboard.insert_text(char)
        time.sleep(random.uniform(*delay_range))

def random_delay(min_sec=ACTION_DELAY_RANGE[0], max_sec=ACTION_DELAY_RANGE[1]):
    """Random delay between actions."""
    delay = random.uniform(min_sec, max_sec)
    print(f"⏳ Waiting {delay:.2f} seconds...")
    time.sleep(delay)

def clean_bio(bio):
    """Clean biography text by removing URLs and emojis."""
    # Remove URLs
    bio = re.sub(r'https?://\S+|www\.\S+', '', bio)
    # Remove emojis (requires emoji package)
    try:
        import emoji
        bio = emoji.replace_emoji(bio, replace='')
    except ImportError:
        print("⚠️ emoji package not installed, skipping emoji removal")
    return bio.strip()

def extract_contacts(text):
    """Extract email addresses and phone numbers from text."""
    # Email regex pattern
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    # Phone number regex pattern (covers most common formats)
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
    
    emails = re.findall(email_pattern, text)
    phones = re.findall(phone_pattern, text)
    
    return {
        'email': ', '.join(emails) if emails else 'not found',
        'phone': ', '.join(phones) if phones else 'not found'
    }

# ====================== PART 3: PLAYWRIGHT LOGIN ======================

def login_and_save_session():
    """Login to Instagram using Playwright and save the session."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        
        # Try to use saved session
        if os.path.exists(PLAYWRIGHT_SESSION):
            print("🔁 Using saved session for auto-login...")
            context = browser.new_context(storage_state=PLAYWRIGHT_SESSION)
        else:
            print("🔐 No saved session found. Logging in manually...")
            context = browser.new_context()
            page = context.new_page()
            
            print("🔐 Logging into Instagram...")
            page.goto("https://www.instagram.com/accounts/login/")
            random_delay()
            
            slow_type(page, "input[name='username']", IG_USERNAME)
            random_delay()
            
            slow_type(page, "input[name='password']", IG_PASSWORD)
            random_delay()
            
            page.click("button[type='submit']")
            random_delay()
            
            # Handle "Save Info" popup
            try:
                page.click("text=Not Now")
                random_delay()
            except Exception:
                pass
            
            # Save the session
            context.storage_state(path=PLAYWRIGHT_SESSION)
            print("💾 Session saved successfully!")
            browser.close()
            return
        
        # If already logged in
        page = context.new_page()
        page.goto("https://www.instagram.com/")
        random_delay(3, 5)
        print("✅ Logged in using saved session.")
        browser.close()

# ====================== PART 4: USERNAME FETCHING ======================

def fetch_following_usernames(target_username):
    """Fetch usernames of accounts a target is following using Playwright."""
    # Make sure we're first logged in
    if not os.path.exists(PLAYWRIGHT_SESSION):
        login_and_save_session()
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state=PLAYWRIGHT_SESSION)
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
            browser.close()
            return []
        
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
                            
                            # Save usernames to temporary file as we go (append mode)
                            with open(TEMP_USERNAME_FILE, "a", newline="", encoding="utf-8") as temp_file:
                                writer = csv.writer(temp_file)
                                writer.writerow([username])
                                
                except Exception as e:
                    print(f"⚠️ Error extracting username: {str(e)}")
                    continue
        
        # Function to scroll the dialog and extract usernames
        def scroll_and_extract():
            print("🔄 Starting to scroll and extract usernames...")
            stable_count = 0
            max_stable_count = 5  # Stop after this many stable scrolls
            scroll_count = 0
            max_scrolls = 10  # Maximum number of scrolls to prevent infinite loops
            
            # Let's first ensure we've captured the initial set of usernames
            get_usernames_from_view()
            print(f"📊 Initial usernames count: {len(usernames)}")
            
            while stable_count < max_stable_count and scroll_count < max_scrolls:
                scroll_count += 1
                print(f"🔄 Scroll attempt #{scroll_count}")
                
                # Direct scrolling using mouse wheel simulation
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
                        if scroll_count % 3 == 0:  # Mix up the scrolling methods
                            print("⌨️ Using PAGE_DOWN key...")
                            page.keyboard.press("PageDown")
                            
                except Exception as e:
                    print(f"⚠️ Scrolling error: {str(e)}")
                
                # Wait for new content to load with variable timing
                wait_time = random.uniform(*SCROLL_WAIT_RANGE)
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
        
        # Convert to usernames.txt for the next part
        with open(USERNAMES_FILE, mode='w', encoding='utf-8') as f:
            for name in usernames:
                f.write(f"{name}\n")
        
        print(f"✅ Usernames also saved to {USERNAMES_FILE} for profile scraping")
        
        # Clean up temporary file
        try:
            os.remove(TEMP_USERNAME_FILE)
            print("🗑️ Temporary file deleted.")
        except FileNotFoundError as e:
            print(f"⚠️ Temporary file not found: {str(e)}")
        
        browser.close()
        return list(usernames)

# ====================== PART 5: PROFILE SCRAPING WITH INSTALOADER ======================

def setup_instaloader():
    """Set up and login to Instaloader."""
    L = instaloader.Instaloader()
    
    # Login with session reuse
    try:
        L.load_session_from_file(IG_USERNAME, SESSION_FILE)
        print("🔐 Logged in to Instaloader using existing session file.")
    except Exception:
        try:
            print(f"🔑 Logging in to Instaloader as {IG_USERNAME}...")
            L.login(IG_USERNAME, IG_PASSWORD)
            L.save_session_to_file(SESSION_FILE)
            print("✅ Instaloader login successful. Session saved.")
        except Exception as e:
            print(f"❌ Instaloader login failed: {e}")
            exit()
    
    return L

def scrape_profiles():
    """Scrape profile data for each username in the list."""
    print("\n" + "="*50)
    print("📊 STARTING PROFILE DATA COLLECTION")
    print("="*50)
    
    # Initialize Instaloader
    L = setup_instaloader()
    
    # Load usernames from file
    if not os.path.exists(USERNAMES_FILE):
        print(f"❌ Error: {USERNAMES_FILE} not found. Run username collection first.")
        return
    
    with open(USERNAMES_FILE, "r") as f:
        usernames = [line.strip() for line in f if line.strip()]
    
    print(f"📋 Loaded {len(usernames)} usernames to process")
    
    # Output data
    data = []
    failed_profiles = []
    
    # Progress tracking
    start_time = time.time()
    
    # Main scraping loop
    try:
        for idx, username in enumerate(usernames, start=1):
            print(f"\n👤 Processing {idx}/{len(usernames)}: @{username}")
            
            try:
                # Fetch profile
                profile = instaloader.Profile.from_username(L.context, username)
                
                # Extract data
                bio = profile.biography
                contacts = extract_contacts(bio)
                
                # Store profile data
                profile_data = {
                    "Username": profile.username,
                    "Full Name": profile.full_name,
                    "Followers": profile.followers,
                    "Following": profile.followees,
                    "Bio": bio,
                    "Email": contacts['email'],
                    "Phone": contacts['phone'],
                    "External URL": profile.external_url or "",
                    "Posts": profile.mediacount,
                    "Is Private": profile.is_private,
                    "Last Updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                data.append(profile_data)
                print(f"✅ Successfully fetched data for @{username}")
                
                # Show some of the extracted data
                print(f"📊 Followers: {profile.followers}, Following: {profile.followees}")
                if contacts['email'] != 'not found':
                    print(f"   📧 Email: {contacts['email']}")
                if contacts['phone'] != 'not found':
                    print(f"   📱 Phone: {contacts['phone']}")
                
            except Exception as e:
                print(f"⚠️ Failed to fetch @{username}: {str(e)}")
                failed_profiles.append(username)
            
            # Save after each profile to prevent data loss
            save_profile_data(data, failed_profiles)
            
            # Random delay per profile with progress info
            if idx < len(usernames):
                delay = random.uniform(*PROFILE_DELAY_RANGE)
                elapsed = time.time() - start_time
                profiles_per_hour = (idx / elapsed) * 3600 if elapsed > 0 else 0
                eta = (len(usernames) - idx) * (elapsed / idx) if idx > 0 else 0
                
                print(f"📈 Progress: {idx}/{len(usernames)} profiles ({idx/len(usernames)*100:.1f}%)")
                print(f"⏱️ Elapsed: {elapsed/60:.1f} min, Speed: {profiles_per_hour:.1f} profiles/hour")
                print(f"🕒 ETA: {eta/60:.1f} minutes")
                print(f"⏳ Waiting {delay:.2f} seconds before next profile...")
                time.sleep(delay)
                
                # Scheduled break
                
                if idx % BREAK_EVERY == 0:
                    break_time = random.uniform(*BREAK_DURATION)
                    print(f"\n⏸️ Taking a longer break for {break_time/60:.1f} minutes...")
                    time.sleep(break_time)
    
    except KeyboardInterrupt:
        print("\n🛑 Program interrupted by user. Saving progress...")
    
    # Final save
    save_profile_data(data, failed_profiles)
    
    # Summary
    print("\n" + "="*50)
    print("📊 SCRAPING COMPLETED")
    print(f"✅ Successfully scraped {len(data)}/{len(usernames)} profiles")
    print(f"⚠️ Failed: {len(failed_profiles)} profiles")
    print(f"📁 Data saved to {PROFILES_CSV} and {PROFILES_EXCEL}")
    print("="*50)

def save_profile_data(data, failed_profiles):
    """Save collected profile data to files."""
    # Save to CSV and Excel
    if data:
        df = pd.DataFrame(data)
        df.to_csv(PROFILES_CSV, index=False)
        
        try:
            df.to_excel(PROFILES_EXCEL, index=False)
        except Exception as e:
            print(f"⚠️ Could not save Excel file: {e}")
    
    # Save failed profiles
    if failed_profiles:
        with open(FAILED_PROFILES, "w") as f:
            for profile in failed_profiles:
                f.write(profile + "\n")

# ====================== PART 6: MAIN PROGRAM ======================



def instagram_following(keyword):
    fetch_following_usernames(keyword)
    output_csv = f"instagram_following_{keyword}.csv"
    output_excel = f"instagram_following_{keyword}.xlsx"
    scrape_profiles(output_csv, output_excel)

# Optional standalone run
if __name__ == "__main__":
    keyword = input("Enter Instagram username: ")
    instagram_following(keyword)

# def main():
#     print("=" * 50)
#     print("📱 INSTAGRAM DATA COLLECTION TOOL")
#     print("=" * 50)
    
#     # Check if we already have a list of usernames
#     if os.path.exists(USERNAMES_FILE):
#         use_existing = input(f"📄 Found existing {USERNAMES_FILE}. Use it? (y/n): ").lower().strip() == 'y'
#         if not use_existing:
#             # Collect usernames first
#             target_account = input("👤 Enter target Instagram account to get following list: ")
#             print(f"🔍 Will collect usernames from @{target_account}'s following list")
#             fetch_following_usernames(target_account)
#     else:
#         # No existing file, collect usernames
#         target_account = input("👤 Enter target Instagram account to get following list: ")
#         print(f"🔍 Will collect usernames from @{target_account}'s following list")
#         fetch_following_usernames(target_account)
    
#     # Now scrape profile data for all usernames
#     scrape_profiles()
    
#     print("\n✨ Program completed successfully!")

# if __name__ == "__main__":
#     main()