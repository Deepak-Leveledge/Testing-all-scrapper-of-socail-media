# import tweepy
# import csv
# import re
# import logging
# from tweepy import StreamingClient


# # Set up logging to track what the agent does
# logging.basicConfig(filename='agent.log', level=logging.INFO, 
#                     format='%(asctime)s - %(message)s')


# # Twitter API credentials
# consumer_key = '0kJj3TDIsjgIC5lu60g2mrrMp'
# consumer_secret = 'qnOXYNcIwV835CYO566Q9Ns5aGNO5WN46BxBN6yFoxbsFo48vA'
# access_token = '1908096246738509824-FTuHmjcFWQKQQbfJGBhwad3WeFLCXz'
# access_token_secret = 'xPPHRjPddNyh1t9XR7JO6bS2GhffkTVvZvmpnlyHOUgbx'
# bearer_token1 = 'AAAAAAAAAAAAAAAAAAAAACIQ0gEAAAAAT0Uz%2BcBVfKC3Ebjnl7nLIZ70YiY%3DhBENPaZSYDSHVvM9KONT9znGkiUrR2Aq07WcyYGmpF8PRWjQDjAAAAAAAAAAAAAAAAAAAAACIQ0gEAAAAAT0Uz%2BcBVfKC3Ebjnl7nLIZ70YiY%3DhBENPaZSYDSHVvM9KONT9znGkiUrR2Aq07WcyYGmpF8PRWjQDj'



# # Authenticate with Twitter
# auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
# auth.set_access_token(access_token, access_token_secret)
# api = tweepy.API(auth)


# # Define a class to listen to the Twitter stream
# class MyStreamListener(tweepy.StreamingClient):
#     def __init__(self, bearer_token):
#         super().__init__(bearer_token)
#     def on_status(self, status):
#         tweet_text = status.text.lower()  # Convert to lowercase for easier matching
#         user_name = status.user.name
#         user_handle = status.user.screen_name

#         # Keywords to detect someone looking for a service
#         keywords = ['looking for', 'need', 'searching for']
#         if any(keyword in tweet_text for keyword in keywords):
#             # Simple extraction of what they’re looking for
#             words = tweet_text.split()
#             service = "Unknown"
#             for i, word in enumerate(words):
#                 if word in ['looking', 'need', 'searching'] and i + 1 < len(words):
#                     service = words[i + 1]  # Take the next word as the service
#                     break

#             # Try to extract contact details (email or phone) if present
#             email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
#             phone_pattern = r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b'
#             emails = re.findall(email_pattern, tweet_text)
#             phones = re.findall(phone_pattern, tweet_text)
#             contact = emails[0] if emails else (phones[0] if phones else f"@{user_handle}")

#             # Log the finding
#             logging.info(f"Found: {user_name} (@{user_handle}) seeks '{service}' | Contact: {contact}")

#             # Save to CSV
#             with open('leads.csv', 'a', newline='', encoding='utf-8') as file:
#                 writer = csv.writer(file)
#                 writer.writerow([user_name, user_handle, service, contact])

#             print(f"User: {user_name} (@{user_handle}) | Service: {service} | Contact: {contact}")

#     def on_error(self, status_code):
#         logging.error(f"Error: {status_code}")
#         if status_code == 420:  # Rate limit reached
#             return False  # Disconnect the stream


# # Start the stream
# # def start_stream():
# #     while True:
# #         try:
# #             logging.info("Starting the Twitter stream...")
# #             myStreamListener = MyStreamListener()
# #             myStream = tweepy.Stream(auth=api.auth, listener=myStreamListener)
# #             myStream.filter(track=['looking for', 'need', 'searching for'])
# #         except Exception as e:
# #             logging.error(f"Stream crashed: {e}")
# #             import time
# #             time.sleep(60)  # Wait 60 seconds before restarting


# def start_stream():
#     # # Twitter API credentials
#     # consumer_key = 'Pp33yrT7rXIaGEISbsogXPFpH'
#     # consumer_secret = 'ZwWeA7GgD4fLvvPIdspoDv9cvb0voqZUOQf1uWxqKQCabEZyTD'

#     # # Create an OAuth2AppHandler object to obtain a bearer token
#     # auth = tweepy.OAuth2AppHandler(consumer_key, consumer_secret)

#     # Get the bearer token
#     # bearer_token = auth.bearer_token1

#     # Create a StreamingClient object with the bearer token
#     streaming_client = tweepy.StreamingClient(bearer_token1)

#     # Create a MyStreamListener object
#     myStreamListener = MyStreamListener(bearer_token1)

#     # Use the streaming client to start the Twitter stream
#     streaming_client.add_rules(tweepy.StreamRule("looking for OR need OR searching for"))
#     streaming_client.on_connect = myStreamListener.on_connect
#     streaming_client.on_tweet = myStreamListener.on_status
#     streaming_client.on_error = myStreamListener.on_error
#     streaming_client.filter(expansions="author_id", tweet_fields="created_at")

#     while True:
#         try:
#             logging.info("Starting the Twitter stream...")
#             streaming_client.start()
#         except Exception as e:
#             logging.error(f"Stream crashed: {e}")
#             import time
#             time.sleep(60)  # Wait 60 seconds before restarting


# # Run the stream and allow graceful exit
# if __name__ == "__main__":
#     try:
#         # Create CSV file with headers if it doesn’t exist
#         with open('leads.csv', 'a', newline='', encoding='utf-8') as file:
#             writer = csv.writer(file)
#             if file.tell() == 0:  # File is empty, write headers
#                 writer.writerow(["Name", "Handle", "Service", "Contact"])
#         start_stream()
#     except KeyboardInterrupt:
#         logging.info("Stream stopped by user")
#         print("Stopped by user (Ctrl+C)")









# import tweepy
# import csv
# import re
# import logging
# import time

# # Set up logging to track what the agent does
# logging.basicConfig(filename='agent.log', level=logging.INFO, 
#                     format='%(asctime)s - %(message)s')

# # Replace with your actual Bearer Token from the Twitter Developer Portal
# bearer_token = 'AAAAAAAAAAAAAAAAAAAAACIQ0gEAAAAAT0Uz%2BcBVfKC3Ebjnl7nLIZ70YiY%3DhBENPaZSYDSHVvM9KONT9znGkiUrR2Aq07WcyYGmpF8PRWjQDj'  # e.g., 'AAAAAAAAAAAAAAAAAAAA...'

# # Define a class to listen to the Twitter stream
# class MyStreamListener(tweepy.StreamingClient):
#     def on_tweet(self, tweet):
#         # Access tweet text and author ID
#         tweet_text = tweet.data['text'].lower()  # Convert to lowercase for easier matching
#         author_id = tweet.data['author_id']
        
#         # Access user info from includes (assuming expansions are used)
#         users = {u['id']: u for u in tweet.includes['users']}
#         user = users.get(author_id)
#         if user:
#             user_name = user['name']
#             user_handle = user['username']
#         else:
#             user_name = "Unknown"
#             user_handle = "Unknown"

#         # Keywords to detect someone looking for a service
#         keywords = ['looking for', 'need', 'searching for']
#         if any(keyword in tweet_text for keyword in keywords):
#             # Simple extraction of what they’re looking for
#             words = tweet_text.split()
#             service = "Unknown"
#             for i, word in enumerate(words):
#                 if word in ['looking', 'need', 'searching'] and i + 1 < len(words):
#                     service = words[i + 1]  # Take the next word as the service
#                     break

#             # Try to extract contact details (email or phone) if present
#             email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
#             phone_pattern = r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b'
#             emails = re.findall(email_pattern, tweet_text)
#             phones = re.findall(phone_pattern, tweet_text)
#             contact = emails[0] if emails else (phones[0] if phones else f"@{user_handle}")

#             # Log the finding
#             logging.info(f"Found: {user_name} (@{user_handle}) seeks '{service}' | Contact: {contact}")

#             # Save to CSV
#             with open('leads.csv', 'a', newline='', encoding='utf-8') as file:
#                 writer = csv.writer(file)
#                 writer.writerow([user_name, user_handle, service, contact])

#             print(f"User: {user_name} (@{user_handle}) | Service: {service} | Contact: {contact}")

#     def on_error(self, status_code):
#         logging.error(f"Error: {status_code}")
#         if status_code == 420:  # Rate limit reached
#             return False  # Disconnect the stream

# # Function to start the stream
# def start_stream():
#     # Initialize the streaming client with the bearer token
#     streaming_client = MyStreamListener(bearer_token)
    
#     # Add rules to filter the stream (Twitter API v2 streaming rules)
#     streaming_client.add_rules(tweepy.StreamRule("looking for OR need OR searching for"))
    
#     # Start the stream with expansions to include user data
#     streaming_client.filter(expansions="author_id", tweet_fields="created_at")

# # Run the stream and allow graceful exit
# if __name__ == "__main__":
#     try:
#         # Create CSV file with headers if it doesn’t exist
#         with open('leads.csv', 'a', newline='', encoding='utf-8') as file:
#             writer = csv.writer(file)
#             if file.tell() == 0:  # File is empty, write headers
#                 writer.writerow(["Name", "Handle", "Service", "Contact"])
        
#         # Start the streaming process
#         start_stream()
#     except KeyboardInterrupt:
#         logging.info("Stream stopped by user")
#         print("Stopped by user (Ctrl+C)")
#     except Exception as e:
#         logging.error(f"Unexpected error: {e}")
#         print(f"An error occurred: {e}")






# from asyncio import streams
# from re import search
import tweepy
import time




# Twitter API credentials
consumer_key = '0kJj3TDIsjgIC5lu60g2mrrMp'
consumer_secret = 'qnOXYNcIwV835CYO566Q9Ns5aGNO5WN46BxBN6yFoxbsFo48vA'
access_token = '1908096246738509824-FTuHmjcFWQKQQbfJGBhwad3WeFLCXz'
access_token_secret = 'xPPHRjPddNyh1t9XR7JO6bS2GhffkTVvZvmpnlyHOUgbx'
bearer_token = 'AAAAAAAAAAAAAAAAAAAAACIQ0gEAAAAAT0Uz%2BcBVfKC3Ebjnl7nLIZ70YiY%3DhBENPaZSYDSHVvM9KONT9znGkiUrR2Aq07WcyYGmpF8PRWjQDjAAAAAAAAAAAAAAAAAAAAACIQ0gEAAAAAT0Uz%2BcBVfKC3Ebjnl7nLIZ70YiY%3DhBENPaZSYDSHVvM9KONT9znGkiUrR2Aq07WcyYGmpF8PRWjQDj'



client = tweepy.Client(bearer_token=bearer_token, consumer_key=consumer_key, consumer_secret=consumer_secret, access_token=access_token, access_token_secret=access_token_secret)

auth =tweepy.OAuth1UserHandler(consumer_key, consumer_secret, access_token, access_token_secret)
api= tweepy.API(auth)


search_keyword=["looking for", "need", "searching for"]

# class MyStreamListener(tweepy.StreamingClient):
#     def on_connect(self):
#         print("Connected to Twitter API")


#     def on_tweet(self, tweet):
#         if tweet.referenced_tweets== None:
#             tweet_text = tweet.text.lower()
#             print(tweet_text)

#             time.sleep(0.2)


# stream= MyStreamListener(bearer_token=bearer_token)

# for keyword in search_keyword:
#     stream.add_rules(tweepy.StreamRule(keyword))
#     stream.filter(tweet_fields=["referenced_tweets", "created_at"])

class MyStream(tweepy.StreamingClient):
    def on_connect(self):
        print("Connected to Twitter API")

    def on_tweet(self, tweet):
        print(tweet.text)

    def on_error(self, status_code):
        print(f"Error: {status_code}")

def start_stream():
    stream = MyStream(bearer_token=bearer_token)
    stream.add_rules(tweepy.StreamRule("looking for OR need OR searching for"))
    stream.filter(expansions="author_id", tweet_fields="created_at")

if __name__ == "__main__":
    start_stream()