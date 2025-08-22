# 




from playwright.sync_api import sync_playwright
import csv
import time
import os
from dotenv import load_dotenv

load_dotenv()

# Use environment variables for credentials
email = os.getenv("FB_EMAIL")
password = os.getenv("FB_PASSWORD")

# Keyword to search for
search_query = "automation services"

with sync_playwright() as p:
    # Launch browser
    browser = p.chromium.launch(headless=False, slow_mo=200)
    page = browser.new_page()

    # Navigate to Facebook
    page.goto('https://www.facebook.com/')
    time.sleep(2) 

    # Log in
    page.click('input[name="email"]')
    page.type('input[name="email"]', email, delay=100)  # 100ms delay between keys
    time.sleep(2) 
    page.click('input[name="pass"]')   
    page.type('input[name="pass"]', password, delay=100)

    time.sleep(2) 
    page.click('button[name="login"]')
    page.wait_for_load_state('networkidle')
    time.sleep(2) 

    # Navigate to search
    page.fill('input[placeholder="Search Facebook"]', search_query)
    page.keyboard.press('Enter')
    page.wait_for_load_state('networkidle')
    time.sleep(2) 

    # Click on 'Posts' tab to filter only posts
    page.click('span:has-text=Posts')
    page.wait_for_load_state('networkidle')

    # Scroll to load more posts
    for _ in range(5):  # Adjust the range for more or fewer posts
        page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
        time.sleep(2)  # Wait for posts to load

    # Extract posts
    posts = page.query_selector_all('div[role="article"]')

    post_data = []
    for post in posts:
        try:
            # Extract post content
            text_element = post.query_selector('div[data-ad-preview="message"]')
            text_content = text_element.inner_text() if text_element else "N/A"

            # Extract likes
            likes_element = post.query_selector('span[class*="likeButton"]')
            likes_count = likes_element.inner_text() if likes_element else "0"

            # Extract comments
            comments_element = post.query_selector('span[class*="commentButton"]')
            comments_count = comments_element.inner_text() if comments_element else "0"

            # Extract image URLs
            images = post.query_selector_all('img')
            image_urls = [img.get_attribute('src') for img in images if img.get_attribute('src')]

            # Append data
            post_data.append({
                'text': text_content,
                'likes': likes_count,
                'comments': comments_count,
                'image_urls': ', '.join(image_urls) if image_urls else "N/A"
            })
        except Exception as e:
            print(f"Error extracting post: {e}")

    # Close browser
    browser.close()

# Save to CSV
with open('facebook_search_posts.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['text', 'likes', 'comments', 'image_urls']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for post in post_data:
        writer.writerow(post)

print("Posts saved to facebook_search_posts.csv!")




# from facebook_scraper import get_posts
# import pandas as pd
# from urllib.parse import urlparse

# def extract_page_slug(url):
#     """
#     Extracts the page slug or ID from a Facebook URL.
#     For example:
#       - 'https://www.facebook.com/openai' returns 'openai'
#       - 'https://www.facebook.com/openai/' returns 'openai'
#     """
#     parsed = urlparse(url)
#     # Remove leading/trailing slashes and split the path to get segments
#     path_segments = parsed.path.strip("/").split('/')
#     # Return the first non-empty segment as the page slug
#     return path_segments[0] if path_segments else None

# def search_facebook_posts(query, page_url, post_count=20):
#     page_slug = extract_page_slug(page_url)
#     if not page_slug:
#         print("Invalid Facebook URL provided!")
#         return

#     data = []
#     # Make sure the URL points to a public page.
#     for post in get_posts(page_slug, pages=2):
#         # Check if the query word(s) is present in the post text.
#         if query.lower() in post.get('text', '').lower():
#             data.append({
#                 'Post Text': post.get('text', ''),
#                 'Post Date': post.get('time', ''),
#                 'Post URL': post.get('post_url', '')
#             })
#             if len(data) >= post_count:
#                 break
    
#     df = pd.DataFrame(data)
#     output_filename = f"{query.replace(' ', '_')}_facebook_posts.csv"
#     df.to_csv(output_filename, index=False)
#     print(f"CSV file created successfully: {output_filename}")

# # Example use:
# page_url = "https://www.facebook.com/NVIDIA.IN/?brand_redir=8409118252"  # Replace with your provided URL
# search_facebook_posts("ai agent automation services", page_url)
