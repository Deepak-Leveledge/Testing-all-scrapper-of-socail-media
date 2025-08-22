# import httpx
# import json
# import re
# import time
# import random

# # List of common User-Agent headers to randomize requests
# USER_AGENTS = [
#     "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/91.0.4472.124 Safari/537.36",
#     "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/537.36",
#     "Mozilla/5.0 (X11; Ubuntu; Linux x86_64) Gecko/20100101 Firefox/89.0",
#     "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/114.0.5735.110 Safari/537.36",
#     "Mozilla/5.0 (iPhone; CPU iPhone OS 14_2 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1",
# ]

# def scrape_instagram_profile(username):
#     headers = {
#         "x-ig-app-id": "936619743392459",
#         "User-Agent": random.choice(USER_AGENTS),
#         "Accept-Language": "en-US,en;q=0.9",
#     }
#     url = f"https://i.instagram.com/api/v1/users/web_profile_info/?username={username}"
    
#     try:
#         response = httpx.get(url, headers=headers, timeout=20)
#     except Exception as e:
#         print(f"Error while requesting {username}: {e}")
#         return None

#     if response.status_code == 200:
#         data = response.json()
#         user_info = data.get("data", {}).get("user", {})
#         bio = user_info.get("biography", "")

#         # Extract email from bio
#         email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
#         email_match = re.search(email_pattern, bio)
#         email = email_match.group() if email_match else None

#         # Extract phone number from bio
#         phone_pattern = r"\d{3}[-.]?\d{3}[-.]?\d{4}"
#         phone_match = re.search(phone_pattern, bio)
#         phone_number = phone_match.group() if phone_match else None

#         return {
#             "username": user_info.get("username"),
#             "full_name": user_info.get("full_name"),
#             "biography": bio,
#             "followers": user_info.get("edge_followed_by", {}).get("count"),
#             "following": user_info.get("edge_follow", {}).get("count"),
#             "email": email,
#             "phone_number": phone_number,
#         }
#     else:
#         print(f"Failed to fetch data for {username}: {response.status_code}")
#         return None

# # Optional: Random usernames generator (example names only)
# def get_random_usernames(n=10):
#     sample_users = [
#         "nike", "zara", "gucci", "fentybeauty", "adidas",
#         "dior", "loreal", "huda", "maybelline", "nyxcosmetics",
#         "ashok_desai_18", "nvvishh", "beingtaniyaoberoi", "fardinsk.7", "mayur_3011_"
#     ]
#     return random.sample(sample_users, n)

# def main():
#     usernames = get_random_usernames(10)  # Get 10 random usernames
#     for username in usernames:
#         data = scrape_instagram_profile(username)
#         if data:
#             print("\n-------------------------")
#             for key, value in data.items():
#                 print(f"{key.capitalize()}: {value}")
#             print("-------------------------\n")
#         # Add randomized delay between 6–12 seconds
#         time.sleep(random.randint(6, 12))

# if __name__ == "__main__":
#     main()




# from playwright.sync_api import sync_playwright
# import time
# import random
# import os

# USERNAME = "kris.hg86"  # ← replace with your username
# PASSWORD = "krish@123"  # ← replace with your password
# COOKIES_PATH = "cookies.json"

# def login_and_save_session(p):
#     print("🔐 Logging in for the first time...")

#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()
#     page.goto("https://www.instagram.com/accounts/login/", timeout=60000)

#     # Wait and input username/password
#     page.wait_for_selector("input[name='username']", timeout=15000)
#     page.click('input[name="username"]')
#     page.type('input[name="username"]', USERNAME, delay=100)  # 100ms delay between keys
#     # page.fill("input[name='username']", USERNAME)
#     time.sleep(random.randint(2, 4))

#     page.click('input[name="password"]')
#     page.type('input[name="password"]', PASSWORD, delay=100)
#     # page.fill("input[name='password']", PASSWORD)

#     time.sleep(random.randint(2, 4))
#     page.click("button[type='submit']")
#     time.sleep(random.randint(2, 4))


#     # Wait for login to complete
#     page.wait_for_url("https://www.instagram.com/", timeout=60000)
#     time.sleep(random.randint(5, 8))

#     # Save cookies
#     context.storage_state(path=COOKIES_PATH)
#     print(f"✅ Cookies saved to {COOKIES_PATH}")

#     browser.close()

# def scrape_instagram_profile(username, p):
#     browser = p.chromium.launch(headless=False , slow_mo=300)
#     context = browser.new_context(storage_state=COOKIES_PATH)
#     page = context.new_page()

#     url = f"https://www.instagram.com/{username}/"
#     page.goto(url, timeout=60000)

#     try:
#         page.wait_for_selector("meta[name='description']", timeout=10000)
#         bio = page.locator("meta[name='description']").get_attribute("content")
#         print(f"\n✅ {username} → {bio}")
#     except Exception as e:
#         print(f"❌ Failed to load {username}: {e}")

#     browser.close()

# def main():
#     usernames = ["nike", "gucci", "zara", "fentybeauty", "mayur_3011_"]

#     with sync_playwright() as p:
#         # Login and save cookies if not already saved
#         if not os.path.exists(COOKIES_PATH):
#             login_and_save_session(p)
#         else:
#             print(f"🟢 Using saved session from {COOKIES_PATH}")

#         for username in usernames:
#             scrape_instagram_profile(username, p)
#             time.sleep(random.randint(6, 12))

# if __name__ == "__main__":
#     main()



# from instagramy import InstagramUser

# user = InstagramUser('nike')
# print(user.fullname)
# print(user.biography)



# from instascrape import Profile

# profile = Profile('nike')
# profile.scrape()
# print(profile.followers)


# import random
# import time
# import instaloader

# loader=instaloader.Instaloader()



# users= ["mahi7781","ashok_desai_18","nike", "gucci", "zara", "fentybeauty", "mayur_3011_","sachintendulkar"]
# for user in users:
#     try:

#         profile= instaloader.Profile.from_username(loader.context,user)
#         print(profile.biography) 
#         print(profile.mediacount)
#         print(profile.followers)
#     except:
#         print(f"Error fetching data for {user}")


#     # Adding delay 
#     delay=random.randint(6, 12)
#     time.sleep(delay)





# import instaloader
# import os
# import random
# import time

# # 🟢 STEP 1: List of public proxies (free proxy IPs and ports)
# proxies = [
#      "http://47.91.65.23:3128",
#     "http://123.154.21.15:8085",
#     "http://5.196.111.145:80",
#     "http://219.93.101.63:80"
#     # Add more proxies from sites like proxyscrape.com
# ]

# # 🟢 STEP 2: Instagram usernames list to scrape
# users = [
#     "ashok_desai_18", "nike", "gucci", "zara",
#     "fentybeauty", "mayur_3011_", "sachintendulkar"
# ]

# # 🟢 STEP 3: Initialize Instaloader once
# loader = instaloader.Instaloader()

# # 🟢 Counters for proxy rotation
# proxy_index = 0
# request_count = 0

# # 🔁 STEP 4: Loop through users
# for user in users:
#     # Rotate proxy every 3 users
#    if request_count % 3 == 0:
#     current_proxy = proxies[proxy_index % len(proxies)].strip()
#     proxy_index += 1

#     if current_proxy:
#         os.environ["http_proxy"] = current_proxy
#         os.environ["https_proxy"] = current_proxy
#         print(f"\n🔁 Using proxy: {current_proxy}")

#     try:
#         profile = instaloader.Profile.from_username(loader.context, user)
#         print(f"\n✅ Username: {user}")
#         print(f"📝 Bio: {profile.biography}")
#         print(f"📸 Posts: {profile.mediacount}")
#         print(f"👥 Followers: {profile.followers}")
#         print("-" * 50)

#     except Exception as e:
#         print(f"\n❌ Error fetching {user}: {e}")

#     request_count += 1
#     time.sleep(random.randint(10, 15))  # Delay between requests



# import instaloader
# import time
# import random

# L = instaloader.Instaloader()
# L.load_session_from_file("kris.hg86")  # Use saved session

# target_user = "nike"
# profile = instaloader.Profile.from_username(L.context, target_user)

# count = 0

# for follower in profile.get_followers():
#     print(f"Username: {follower.username}")

#     # ⏱️ Add human-like delay
#     delay = random.randint(10, 20)  # Random delay between 6 to 15 seconds
#     print(f"⏳ Sleeping for {delay} seconds to mimic human behavior...")
#     time.sleep(delay)

#     count += 1
#     if count >= 20:  # Limit to 50 followers
#         print("🚶‍♂️ Pausing for 60 seconds after 10 users...")
#         time.sleep(60)

#         break
















import random
import time
import csv
import re
import instaloader
from datetime import datetime

def clean_bio(bio):
    """Remove URLs from bio text"""
    if bio:
        # Pattern to match URLs
        url_pattern = r'https?://\S+|www\.\S+'
        return re.sub(url_pattern, '', bio).strip()
    return ""

def random_delay(min_delay=3, max_delay=8):
    """Add a random delay to mimic human behavior"""
    delay = random.uniform(min_delay, max_delay)
    time.sleep(delay)

def find_related_accounts(loader, seed_accounts, depth=1, max_accounts=20):
    """Find related accounts by examining who seed accounts are following"""
    related_accounts = set()
    
    print(f"Finding related accounts using {len(seed_accounts)} seed accounts...")
    
    for seed in seed_accounts:
        try:
            # Get profile data for seed account
            profile = instaloader.Profile.from_username(loader.context, seed)
            print(f"Examining followers of {seed} (has {profile.followees} followees)")
            
            # Get accounts that the seed account follows
            count = 0
            for followee in profile.get_followees():
                if followee.username not in seed_accounts and followee.username not in related_accounts:
                    related_accounts.add(followee.username)
                    count += 1
                
                # Add random delay between requests
                random_delay(1, 3)
                
                # Limit the number of accounts we process
                if count >= max_accounts // len(seed_accounts):
                    break
                    
            print(f"Found {count} related accounts from {seed}")
            
        except Exception as e:
            print(f"Error processing seed account {seed}: {e}")
            random_delay(10, 15)
    
    return list(related_accounts)

def scrape_instagram_profiles():
    """Scrape Instagram profiles with login and alternative to search"""
    # Instagram login credentials
    instagram_username = "krish_virgo_23"  # Your username
    instagram_password = "krish@08"  # Your password
    
    # Define seed accounts relevant to your search terms
    seed_accounts = [
        "digitalmarketing", 
        "marketingagency", 
        "socialmediamarketing",
        "hubspot",
        "buffer"
    ]
    
    # Also include any specific accounts you want to scrape
    specific_accounts = ["mahi7781", "sachintendulkar", "nike", "gucci", "zara"]
    
    # Output file 
    output_file = "instagram_profiles_data.csv"
    
    # Initialize Instaloader
    loader = instaloader.Instaloader()
    
    # Login
    try:
        print(f"Logging in as {instagram_username}...")
        loader.login(instagram_username, instagram_password)
        print("Login successful!")
        # Add longer delay after login
        time.sleep(random.uniform(10, 15))
    except Exception as e:
        print(f"Login failed: {e}")
        return
    
    # Find related accounts based on the seed accounts
    related_accounts = find_related_accounts(loader, seed_accounts, max_accounts=30)
    
    # Combine all accounts to scrape
    profiles_to_scrape = specific_accounts + related_accounts
    profiles_to_scrape = list(dict.fromkeys(profiles_to_scrape))  # Remove duplicates
    
    print(f"\nPreparing to scrape {len(profiles_to_scrape)} profiles...")
    
    # Initialize CSV file
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['username', 'full_name', 'bio', 'followers', 'following', 'posts_count', 
                     'is_business', 'business_category', 'is_verified', 'external_url', 'scrape_time']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        # Scrape each profile
        for idx, username in enumerate(profiles_to_scrape):
            print(f"\nProcessing {idx+1}/{len(profiles_to_scrape)}: {username}")
            try:
                # Get profile data
                profile = instaloader.Profile.from_username(loader.context, username)
                
                # Clean biography text to remove URLs
                clean_biography = clean_bio(profile.biography)
                
                # Prepare data for CSV
                profile_data = {
                    'username': profile.username,
                    'full_name': profile.full_name,
                    'bio': clean_biography,
                    'followers': profile.followers,
                    'following': profile.followees,
                    'posts_count': profile.mediacount,
                    'is_business': profile.is_business_account,
                    'business_category': profile.business_category_name,
                    'is_verified': profile.is_verified,
                    'external_url': profile.external_url or "",
                    'scrape_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                # Write to CSV
                writer.writerow(profile_data)
                csvfile.flush()  # Flush data to file immediately
                
                # Print summary
                print(f"✓ Scraped: {profile.username} | Followers: {profile.followers} | Posts: {profile.mediacount}")
                
                # Add random delay between requests to appear human-like
                if idx < len(profiles_to_scrape) - 1:  # Don't delay after last profile
                    delay_time = random.uniform(6, 15)
                    print(f"Waiting {delay_time:.1f} seconds before next profile...")
                    time.sleep(delay_time)
                    
            except Exception as e:
                print(f"Error processing {username}: {e}")
                # Write error to CSV
                error_data = {
                    'username': username,
                    'full_name': "ERROR",
                    'bio': f"Failed to scrape: {str(e)}",
                    'followers': 0,
                    'following': 0,
                    'posts_count': 0,
                    'is_business': False,
                    'business_category': "",
                    'is_verified': False,
                    'external_url': "",
                    'scrape_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                writer.writerow(error_data)
                csvfile.flush()
                
                # Add longer delay after error to avoid detection
                delay_time = random.uniform(15, 30)
                print(f"Error encountered. Waiting {delay_time:.1f} seconds...")
                time.sleep(delay_time)

if __name__ == "__main__":
    scrape_instagram_profiles()