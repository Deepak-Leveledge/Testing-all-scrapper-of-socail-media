from concurrent.futures import wait
from math import e
from pydoc import cli

from twikit import Client, TooManyRequests # for the client
import time
from datetime import datetime
import csv # for writing to csv
from configparser import ConfigParser # for storing the credentials
from random import randint
import asyncio
import os 
import re




MINIMUM_TWEETS = 100
QUERIES = [
    "Ai agent servies",
    "looking for machine learning engineer", 
    "need linkedin outreach automation services",
    "sales automation services",
   
]


async def get_tweets(client,tweet_count,query):
        
        

        

   
        print(f"{datetime.now()} - Getting tweets...")
        tweets=  await client.search_tweet(query=str(query), product='Latest')
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        phone_pattern = r'\b(?:\+91[\-\s]?)?[789]\d{9}\b'

        count_for_query=0
        while tweets and count_for_query < MINIMUM_TWEETS:
            for tweet in tweets:
                tweet_count+=1
                count_for_query+=1


                email_matches = re.findall(email_pattern, tweet.text)
                phone_matches = re.findall(phone_pattern, tweet.text)

                email = email_matches[0] if email_matches else "Not Found"
                phone = phone_matches[0] if phone_matches else "Not Found"


                tweet_data=[tweet_count,
                             tweet.user.name, 
                             tweet.text, 
                             tweet.created_at, 
                             tweet.retweet_count, 
                             tweet.favorite_count,
                             query,
                             email,
                             phone]
                # print(tweet_data)
                



                

                with open("Twitter-tweets.csv", "a", newline="") as file:
                 writer = csv.writer(file)
                 writer.writerow(tweet_data)


                # if not tweets:
                #   print(f"{datetime.now()} - More Tweets are not found  !")
                #   break
           


                if count_for_query >= MINIMUM_TWEETS:
                 print(f"{datetime.now()} ✅ Got {count_for_query} tweets for query '{query}'")
                 return tweet_count
                
               
                
            # Random wait to avoid rate limiting 
            print(f"📥 Total tweets collected so far: {tweet_count}")
            # print(f"📥 Total tweets collected for query '{query}' so far: {count_for_query}")
            wait_time = randint(1, 10)
            print(f"{datetime.now()} - Getting next tweets after {wait_time} seconds...")
            time.sleep(wait_time)

            try:
                # print(f"{datetime.now()} - Getting next tweets after.......")
                tweets= await tweets.next()
            except Exception as e :
                print(f"{datetime.now()} - Error: {e}")
                break





       

        print(f"✅ Done extracting for query '{query}'. Total so far: {tweet_count} tweets.")

        return tweet_count



async def main():
    #Loading the credentials from config file
    config = ConfigParser()
    config.read('config.ini')
    username = config['X']['username']
    email = config['X']['email']
    password = config['X']['password']


    # Creating Csv file 
    with open("Twitter-tweets.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(['Tweet_count', 'Username', 'Text', 'Created At', 'Retweets', 'Likes', 'Query', 'Email', 'Phone'])

    # checking if the cookies file exists 
    # if it exists then load the cookies and login using the cookies
    # if it does not exist then login using the credentials and save the cookies
    # and then login using the credentials and save the cookies
    client = Client(language='en-US')
    if os.path.exists("cookies.json"):
        client.load_cookies("cookies.json")
        print("✅ Cookies loaded. Logged in using saved session.")
    else:
        await client.login(auth_info_1=username, auth_info_2=email, password=password)
        client.save_cookies("cookies.json")
        print("🔐 Logged in and cookies saved.")

    
    # Step 1: Search for tweets
    tweet_count = 0
    # tweets = None

   
    for query in QUERIES:
        print(f"\n🔍 Started searching for: {query}")
        # # Step 2: Search for tweets
        # tweets_count= await client.search_tweet(quesry=query, product='Latest')
        # print(f"found {len(tweets_count)} tweers for quesry {query}")

        try:
            tweet_count = await get_tweets(client, tweet_count, query)
            print(f"📊 After query '{query}' → Total collected: {tweet_count}")

        except TooManyRequests as e:
            rate_limit_reset = datetime.fromtimestamp(e.rate_limit_reset)
            print(f"⏳ Rate limit hit. Wait until {rate_limit_reset}")
            wait_time = rate_limit_reset - datetime.now()
            time.sleep(wait_time.total_seconds())
            continue

        #  # ✅ Move this inside the loop!
        # if tweet_count >= MINIMUM_TWEETS:
        #  print(f"✅ Reached overall goal: {tweet_count} tweets. Stopping.")
        # break  # ✅ Stop here if target met

    

    # print(f"{datetime.now()}  -- 🎉 Done extracting tweets! Total collected: {tweet_count}")
    print(f"\n🎯 FINAL TOTAL: {tweet_count} tweets collected from all queries.")


       
       

      


    



   


# Run the async function
client = asyncio.run(main())

