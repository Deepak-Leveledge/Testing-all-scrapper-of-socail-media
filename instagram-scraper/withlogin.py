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



def random_delay(min_delay=5, max_delay=10):
    """Add a random delay to mimic human behavior"""
    delay = random.uniform(min_delay, max_delay)
    time.sleep(delay)
    
def scrape_instagram_profiles():
    """Scrape Instagram profiles with login and save to CSV"""
    # Instagram login credentials
    instagram_username = "krish_virgo_23"  # Replace with your username
    instagram_password = "krish@08"  # Replace with your password
    
    # Define search terms or specific usernames
    search_terms = ["marketing agency", "digital marketing", "social media agency"]
    usernames = ["digitalmarketingagency.online","mahi7781", "sachintendulkar", "nike", "gucci", "zara","krish_virgo_23","deeepak_086"]
    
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
    
    # Initialize CSV file
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['username', 'full_name', 'bio', 'followers', 'following', 'posts_count', 
                     'is_business', 'business_category', 'is_verified', 'external_url', 'scrape_time']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        profiles_to_scrape = []
        
        # If specific usernames are provided
        if usernames:
            profiles_to_scrape.extend(usernames)
        
        # If search terms are provided
        if search_terms:
            for term in search_terms:
                print(f"\nSearching for profiles related to: {term}")
                try:
                    # Using TopSearchResults to find profiles matching the search term
                    search_results = instaloader.TopSearchResults(loader.context, term).get_profiles()
                    for profile in search_results:
                        profiles_to_scrape.append(profile.username)
                    
                    print(f"Found {len(search_results)} profiles for term '{term}'")
                    random_delay(5, 10)
                except Exception as e:
                    print(f"Error searching for term '{term}': {e}")
                    random_delay(15, 20)  # Longer delay after error
        
        # Remove duplicates while preserving order
        profiles_to_scrape = list(dict.fromkeys(profiles_to_scrape))
        
        print(f"\nPreparing to scrape {len(profiles_to_scrape)} profiles...")
        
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