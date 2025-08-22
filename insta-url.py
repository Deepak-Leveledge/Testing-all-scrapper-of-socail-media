# import re

# # Input and output file paths
# input_file = "insta-username-url.txt"         # Tumhari file jisme URLs hain
# output_file = "usernames.txt"   # Output file jisme usernames store honge

# # Read URLs from file
# with open(input_file, "r") as f:
#     urls = f.readlines()

# # Extract usernames
# usernames = []
# for url in urls:
#     match = re.search(r"instagram\.com/([A-Za-z0-9_.]+)", url.lower())
#     if match:
#         usernames.append(match.group(1))

# # Write usernames to output file
# with open(output_file, "w") as f:
#     for username in usernames:
#         f.write(username + "\n")

# print(f"{len(usernames)} usernames saved to {output_file}")






# import re

# # Input file path
# input_file = "insta-username-url.txt"  # Tumhari file jisme URLs hain

# # Read URLs from file
# with open(input_file, "r") as f:
#     urls = f.readlines()

# # Extract usernames into a list
# usernames = []
# for url in urls:
#     match = re.search(r"instagram\.com/([A-Za-z0-9_.]+)", url.lower())
#     if match:
#         usernames.append(match.group(1))

# # Print the final list
# print(usernames)



# ['shinchanmemes', 'tharkiiduniya', 'jeejaji', '_naughtyadults_', 'theloverspoint69', 'music.love.quotes', 'sarcastic.joker', 'theadulthumour', 'ifriendshipdaily', 'viralspoof', 'vulgar_society', 'desi.crap', 'comedycollege', 'trollgramofficial', 'just.naughty.stuff', 'hightrolls', 'desi.company', 'brainchod', 'tru_feeling', 'roflbc', 'feelthroughwords', '_naughtysociety', 'daily_over_dose', 'terebinyaara', '_life.of.student_', 'sorryygirlss', 'adultfamily', 'chutiyapa_overdose', '_love_school_', 'high.br0', 'school.days_', 'haq_se_single', 'trollscasm', 'just.indian.stuff', 'desi.joke', 'singles.society', 'superhumour', 'log.kis.kisko.tokenge', 'papiduniyaa', 'thedearcrush', 'the_engineer_bro', 'whatsapphindijokes', 'schoolslife0', 'funny_hindi_jokes_', 'kapilsharma_jokes', 'hasi_ka_khajana', 'chatpte_chutkule', 'jokes_hi_jokes', 'hindi_shayri_tbnp', 'theschool_life', 'coupleschoool', 'coolfact_loverz', 'crazybakchodi', 'crush.factors', 'epic.like.bro', 'funnychatsofficial', 'belikebroinsta', '_love.school__', 'desihumorinsta', 'majaakofficial', 'sakhth.launda', '_frndship.goals_', 'adultsutta', 'adultcharger', 'singlezakir', 'adult.sins', 'high.wits', 'tera_bhaii', 'be.indian', 'naughtyinsta69_', 'desihumour69', 'stuntkedeewaneofficial', 'haqse.naughty', 'theflirtytrolls', 'thenaughtybro', 'naughtystudents69', 'comedy.jokesofficial', 'theflirtynation', 'single.sakht', 'idioticnation', 'attitude_status_page', 'desi.bakchod', 'thenaughtytrolls', 'sarcasmiclol', '69.flix', 'funnybr0', 'naughtygagz', '_tharkigyan', 'the69humour', 'sarcastictube', 'sarifgirls', 'sexysansar_', 'pro.facts', 'trollscharger', '69.students', 'chutiya.spotted', 'kyunbc', 'bollywoodbinge', 'indian.dose', 'nastytrolls', 'adult_empire_', 'brocasm', 'desithuglife', 'thenastysociety', 'reletionship_stats', 'filmygyanpictures', 'desi.empire', 'filmygyanvideos', 'memecentral.teb', 'humourcentral.teb', 'nation.video', 'thatsengineering', 'myfriendshiplife', 'bestieworld_', 'coupleschoool', 'friendshipgangs', '_schooldayss', 'broken.lines.143', 'painful_tales_', 'flirtingchats', 'flirting.lines', 'flirt.karo', 'broken_status____', 'sariflog', 'gharrehkedekh', 'justbackbencherrs', 'stud.boyss', 'studentscolours', '_naughtytales', 'crush.factors', 'trufriends.in', '_frnds.forever_', 'theadulthub_', '_naughtysquad_', 'memecultures.in', 'naughtyhumours', '_naughtysarcasm', '_naughtyjokes', 'devar.jee', 'be_tharaki', 'idioticschool', 'beingtroll', 'trollcharger', 'singlezakir', 'idioticgags', 'desihumour69', 'epicsansar', 'flirtygang', 'singles.school', 'ashleelschool', 'ashleelbillu', 'ashleelsociety', 'ashleelkingdom', 'ashleelsansar', '_ashleelbro_', 'ashleelhomie', 'ashleelhomie', 'ashleeldude', 'schoooldays', 'indian.dose', 'theindiansarcasm', 'thecrushfeeling', 'nautanki.hoon', 'besties_foreveerr', 'single.sakht', '_aww_wali_feeling', 'school.memory_', 'haramii.bacha', '_romantictales', 'schoool.memories', 'fucckchodiii', '_superbakchod_', 'bestfriends.loverz', 'thebackbencherrs', 'school.waala.pyaar', 'frendspoint', 'the_deep_thinker', 'lastbenchers.in', 'togetherforever._._', 'fun_factorss', 'ourfriendshipdays', 'ourcollegedays', 'couplesocietty', 'epic.like.bro', 'tera_bhaii', 'theflirtyworld', 'epicflirtyworld', 'theflirtybro', 'theflirtytrolls', 'theflirtynation', 'haqse.naughty', 'haq_se_engineers', 'the.troll.factory', 'theschool_life', 'chutiya.spotted', 'pehla.pyar', '_love.school__', 'untoldfeelings143', '__cute__relationship__', 'laughtercolours', 'the_engineer_bro', 'the_ultimate_trolls_', 'thebackbenchrs', 'theindiansarcasm', 'just.lol.things', 'theindianfever', 'humourcentral.teb', 'the_deep_thinker', 'knowledgecentral.teb', 'brocasm', '_life.of.student_', 'thebackbencherrs', 'school.days__', 'idioticschool', 'ghantagram_memes', 'desi.company', 'papiduniyaa', 'trollgramofficial', 'sexysansar_']






# import instaloader
# import pandas as pd
# import re
# import time
# import random
# import openpyxl

# # Configurable delay settings
# DELAY_PER_PROFILE = (10, 15)     # seconds (min, max)
# BREAK_EVERY = 5              # profiles
# BREAK_DURATION = (120 ,180)      # seconds (min, max)

# # Login credentials
# IG_USERNAME = "krish_virgo_23"
# IG_PASSWORD = "krish@08"

# # Initialize Instaloader
# L = instaloader.Instaloader()

# # Login
# try:
#     L.login(IG_USERNAME, IG_PASSWORD)
#     print("✅ Login successful.")
# except Exception as e:
#     print(f"❌ Login failed: {e}")
#     exit()

# # Load usernames
# with open("usernames.txt", "r") as f:
#     usernames = [line.strip() for line in f if line.strip()]

# # Output data
# data = []

# # Scraping loop
# for idx, username in enumerate(usernames, start=1):
#     try:
#         profile = instaloader.Profile.from_username(L.context, username)
#         bio = profile.biography
#         email = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", bio)
#         phone = re.findall(r"\+?\d[\d\s().-]{7,}\d", bio)
#         data.append({
#             "Username": profile.username,
#             "Full Name": profile.full_name,
#             "Followers": profile.followers,
#             "Following": profile.followees,
#             "Bio": bio,
#             "Email": ", ".join(email) if email else "Email not present in bio" ,
#             "Phone": ", ".join(phone) if phone else "Phone not present in bio",
#             "External URL": profile.external_url or ""
#         })
#         print(f"✅ Fetched: {username}")

#     except Exception as e:
#         print(f"⚠️ Skipping {username}: {e}")
    
#     # Random delay after each profile
#     delay = random.uniform(*DELAY_PER_PROFILE)
#     print(f"⏳ Waiting {delay:.2f} seconds...")
#     time.sleep(delay)

#     # Break after every N profiles
#     if idx % BREAK_EVERY == 0:
#         break_time = random.uniform(*BREAK_DURATION)
#         print(f"⏸️ Taking a break for {break_time:.2f} seconds...")
#         time.sleep(break_time)

# # Save to DataFrame
# df = pd.DataFrame(data)
# print("\n📋 Final Data:")
# print(df)

# # Optional: Save to CSV
# df.to_csv("instagram_profiles.csv", index=False)
# print("\n📁 CSV file 'instagram_profiles.csv' saved successfully.")


# df.to_excel("instagram_profiles.xlsx", index=False)
# print("\n📁 Excel file 'instagram_profiles.xlsx' saved successfully.")





import instaloader
import pandas as pd
import re
import time
import random
import openpyxl
import os


# Configurable delay settings
DELAY_PER_PROFILE = (20, 25)     # seconds (min, max)
BREAK_EVERY = 5                  # profiles
BREAK_DURATION = (120, 180)      # seconds (min, max)


# Login credentials
IG_USERNAME = "krish_virgo_23"
IG_PASSWORD = "krish@08"
SESSION_FILE = f"{IG_USERNAME}.session"

# Initialize Instaloader
L = instaloader.Instaloader()

# Login with session reuse
try:
    L.load_session_from_file(IG_USERNAME, SESSION_FILE)
    print("🔐 Logged in using existing session file.")
except Exception:
    try:
        L.login(IG_USERNAME, IG_PASSWORD)
        L.save_session_to_file(SESSION_FILE)
        print("✅ Login successful. Session saved.")
    except Exception as e:
        print(f"❌ Login failed: {e}")
        exit()

# Load usernames
with open("usernames.txt", "r") as f:
    usernames = [line.strip() for line in f if line.strip()]

# Output data
data = []
failed_profiles = []

# Save results
def save_data(data, failed_profiles):
    df = pd.DataFrame(data)
    df.to_csv("instagram_profiles.csv", index=False)
    df.to_excel("instagram_profiles.xlsx", index=False)
    print("\n📁 Data saved to 'instagram_profiles.csv' and 'instagram_profiles.xlsx'.")

    if failed_profiles:
        with open("failed_profiles.txt", "w") as f:
            for profile in failed_profiles:
                f.write(profile + "\n")
        print(f"⚠️ Failed profiles saved to 'failed_profiles.txt' ({len(failed_profiles)} profiles).")

# Main scraping loop
try:
    for idx, username in enumerate(usernames, start=1):
        try:
            profile = instaloader.Profile.from_username(L.context, username)
            bio = profile.biography
            email = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", bio)
            phone = re.findall(r"\+?\d[\d\s().-]{7,}\d", bio)
            data.append({
                "Username": profile.username,
                "Full Name": profile.full_name,
                "Followers": profile.followers,
                "Following": profile.followees,
                "Bio": bio,
                "Email": ", ".join(email) if email else "Email not present in bio",
                "Phone": ", ".join(phone) if phone else "Phone not present in bio",
                "External URL": profile.external_url or ""
            })
            print(f"✅ Fetched: {username}")

        except Exception as e:
            print(f"⚠️ Skipping {username}: {e}")
            failed_profiles.append(username)

        # Save after each profile
        save_data(data, failed_profiles)

        # Random delay per profile
        delay = random.uniform(*DELAY_PER_PROFILE)
        print(f"⏳ Waiting {delay:.2f} seconds...")
        time.sleep(delay)

        # Scheduled break
        if idx % BREAK_EVERY == 0:
            break_time = random.uniform(*BREAK_DURATION)
            print(f"⏸️ Taking a break for {break_time:.2f} seconds...")
            time.sleep(break_time)

except KeyboardInterrupt:
    print("\n🛑 Program interrupted. Saving progress...")
    save_data(data, failed_profiles)
    print("✅ Graceful shutdown complete.")
