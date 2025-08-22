
import random
import time
import csv
import re
import emoji
from datetime import datetime
from dotenv import load_dotenv
import os
from playwright.sync_api import sync_playwright
import instaloader

load_dotenv()

def clean_bio(bio):
    bio = re.sub(r'https?://\S+|www\.\S+', '', bio)
    bio = emoji.replace_emoji(bio, replace='')
    return bio.strip()

def extract_contacts(text):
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

def long_safe_delay(min_sec=45, max_sec=90):
    """Longer delay to simulate realistic human pauses"""
    delay = random.uniform(min_sec, max_sec)
    print(f"🕒 Long wait to stay under Instagram radar: {delay:.2f} seconds...")
    time.sleep(delay)

def break_time(min_sec=300, max_sec=600):  ## break time for 5-10 minutes
    """Take a long break like a real human after fatigue"""
    delay = random.uniform(min_sec, max_sec)
    print(f"🛑 Taking a safe break... resting for {int(delay/60)} minutes.")
    time.sleep(delay)

def login_and_scrape_profiles(keywords):
    insta_username = os.getenv("IG_USERNAME")
    password = os.getenv("IG_PASSWORD")

    MAX_PROFILES = 20 # Maximum number of profiles to scrape per keyword

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Headless False for human behavior

        if os.path.exists("insta_session.json"):
            print("🔁 Using saved session for auto-login...")
            context = browser.new_context(storage_state="insta_session.json")
            page = context.new_page()
        else:
            print("🔐 No saved session found. Logging in manually...")
            context = browser.new_context()
            page = context.new_page()

            print("🔐 Logging into Instagram...")
            page.goto("https://www.instagram.com/accounts/login/")
            random_delay(2, 4)

            slow_type(page, "input[name='username']", insta_username)
            random_delay(2, 3)
            slow_type(page, "input[name='password']", password)
            random_delay(1, 2)
            page.click("button[type='submit']")
            random_delay(8, 12)

            # Handle "Save Info" popup
            try:
                page.click("text=Not Now")
                random_delay(3, 5)
            except Exception:
                pass 

            # ✅✅ SAVE THE SESSION after successful login
            context.storage_state(path="insta_session.json")
            print("💾 Session saved successfully!")

        output_file = "instagram_scraped_playwright.csv"
        file_exists = os.path.isfile(output_file)
        
        with open(output_file, 'a', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['username', 'full_name', 'bio', 'followers', 'following', 'posts_count','email','phone', 'scrape_time']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            if not file_exists or os.stat(output_file).st_size == 0:
                 writer.writeheader()

            # Load already scraped usernames to avoid duplicates
            existing_usernames = set()
            if os.path.exists(output_file):
                with open(output_file, 'r', encoding='utf-8') as f:
                  reader = csv.DictReader(f)
                for row in reader:
                  existing_usernames.add(row['username'])
            
            if not file_exists:
                writer.writeheader()

            for keyword in keywords:
                print(f"🔍 Searching for: {keyword}")
                page.goto("https://www.instagram.com/")
                random_delay(5, 8)

                # ✅ STEP 1: Click on search icon (the magnifying glass)
                try:
                    page.click("svg[aria-label='Search']")
                    print("✅ Clicked on search icon")
                    random_delay(2, 4)
                except Exception as e:
                    print(f"⚠️ Could not click search icon: {e}")
                    continue

                # ✅ STEP 2: Type into search field
                try:
                    search_input = page.query_selector("input[placeholder='Search']")
                    if search_input:
                        slow_type(page, "input[placeholder='Search']", keyword)
                        print(f"✅ Typed '{keyword}' in search")
                        random_delay(10, 15)
                    else:
                        print("⚠️ Search input field not found")
                        continue
                except Exception as e:
                    print(f"⚠️ Error typing search term: {e}")
                    continue

                # ✅ STEP 3: Wait for and extract search suggestions from the left panel
                try:
                    # Wait for the search results container with class attributes that appear in your HTML
                    page.wait_for_selector("div.x9f619", timeout=20000)
                    print("✅ Search results loaded")
                    
                    # Target specifically the anchor tags with href attributes in the search results
                    # This directly targets the links you showed in your HTML sample
                    search_results = page.query_selector_all("div.x9f619 a[href^='/']")
                    print(f"Found {len(search_results)} search result items")
                    
                    usernames = []
                    
                    # Loop through each anchor element and extract the username from href
                    for result in search_results:
                        try:
                            href = result.get_attribute("href")
                            if href and href.startswith('/') and href.endswith('/'):
                                # Extract username from format "/username/"
                                username = href.strip('/') 
                                
                                # Check if it's a valid username (not empty and doesn't contain paths)
                                if username and len(username) > 2 and '/' not in username:
                                    print(f"Found username: {username}")
                                    usernames.append(username)
                        except Exception as e:
                            print(f"⚠️ Error extracting username: {e}")
                            continue
                    
                    # Take a screenshot to help debug if needed
                    page.screenshot(path="search_results.png")
                    print(f"📸 Saved screenshot of search results as search_results.png")
                
                    if not usernames:
                        print("⚠️ No usernames found in search results")
                        continue
                        
                    # Remove duplicates and limit to 10 profiles
                    usernames = list(set(usernames))[:10]
                    print(f"✅ Usernames extracted: {usernames}")
                    
                except Exception as e:
                    print(f"⚠️ Failed to extract usernames: {e}")
                    continue

                random_delay(5, 8)

                # Start Instaloader part
                print("🚀 Starting Instaloader scraping...")

                L = instaloader.Instaloader()

                try:
                    # Use the session file if it exists
                    session_filename = f"{insta_username}.session"
                    if os.path.exists(session_filename):
                        print(f"🔁 Using saved Instaloader session from {session_filename}...")
                        try:
                            L.load_session_from_file(insta_username, session_filename)
                            print("✅ Instaloader session loaded successfully")
                        except Exception as e:
                            print(f"⚠️ Failed to load session, will try fresh login: {e}")
                            print("Username:", insta_username)
                            print("Password:", password)  
                            L.login(insta_username, password)
                            L.save_session_to_file(username)
                    else:
                        print("🔐 No Instaloader session found. Logging in fresh...")
                        # Ensure we're using the correct login method - this may need adjustments based on Instaloader version
                        L.login(insta_username, password)
                        # print("Username:", insta_username)
                        # print("Password:", password)
                        L.save_session_to_file(username)
                        print("✅ Instaloader login successful and session saved")
                except Exception as e:
                    print(f"⚠️ Instaloader login error: {e}")
                    print("📌 Trying to scrape without login (limited functionality)...")
                    # print("Username:", insta_username)
                    # print("Password:", password)

                    
                    # If login fails, we'll continue without logging in (limited functionality)
                    # Create a wrapper for manual profile scraping
                    # def scrape_profile_basic(username):
                    #     try:
                    #         profile_data = {
                    #             'username': username,
                    #             'full_name': "N/A (Login required)",
                    #             'bio': "N/A (Login required)",
                    #             'followers': 0,
                    #             'following': 0,
                    #             'posts_count': 0,
                    #             'scrape_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    #         }
                    #         print(f"✅ Added basic info for: {username} (without login)")
                    #         return profile_data
                    #     except Exception as e:
                    #         print(f"⚠️ Error creating basic profile data: {e}")
                    #         return None

                for idx, profile_username in enumerate(usernames):
                    try:
                        print(f"📊 Scraping profile: {profile_username} ({idx+1}/{len(usernames)})")
                        
                        # If Instaloader login failed, use the basic scraper
                        # if 'scrape_profile_basic' in locals():
                        #     profile_data = scrape_profile_basic(profile_username)
                        #     if profile_data:
                        #         writer.writerow(profile_data)
                        #         csvfile.flush()
                        #     continue
                            
                        # Otherwise use Instaloader as normal
                        try:
                            profile = instaloader.Profile.from_username(L.context, profile_username)
                            
                            # Optional: Only scrape profiles with more than 1000 followers
                            # if profile.followers < 1000:
                            #     print(f"⚠️ Skipping {profile_username} (only {profile.followers} followers)")
                            #     continue

                            profile_data = {
                                'username': profile.username,
                                'full_name': profile.full_name,
                                'bio': clean_bio(profile.biography),
                                'followers': profile.followers,
                                'following': profile.followees,
                                'posts_count': profile.mediacount,
                                'email': extract_contacts(profile.biography)['email'],
                                'phone': extract_contacts(profile.biography)['phone'],
                                'scrape_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            }

                            print(f"✅ Scraped: {profile_username}")
                            writer.writerow(profile_data)
                            csvfile.flush()
                            existing_usernames.add(profile_username)
                        except Exception as e:
                            print(f"⚠️ Error with Instaloader profile: {e}")
                            # If Instaloader fails for this profile, use basic info
                            # profile_data = {
                            #     'username': profile_username,
                            #     'full_name': "Error retrieving",
                            #     'bio': "Error retrieving",
                            #     'followers': 0,
                            #     'following': 0,
                            #     'posts_count': 0,
                            #     'scrape_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            # }
                            # writer.writerow(profile_data)
                            # csvfile.flush()
                            # print(f"⚠️ Added basic info for {profile_username} due to error")
    
                        long_safe_delay(30, 50)
                        

                        if (idx+1) % 5 == 0:
                            break_time(100, 200)  # Shorter break every 5 profiles

                    except Exception as e:
                        
                        print(f"⚠️ Failed to scrape {profile_username}: {e}")
                        random_delay(10, 20)
                        continue
                    
                random_delay(10, 20)  # Delay between keywords
                
        browser.close()
        print("✅ Scraping completed successfully!")

if __name__ == "__main__":
    search_terms = input("Enter keywords separated by comma: ").split(',')
    search_terms = [term.strip() for term in search_terms if term.strip()]
    login_and_scrape_profiles(search_terms)