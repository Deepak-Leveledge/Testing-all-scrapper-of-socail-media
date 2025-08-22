# import csv
# import re

# # Input aur Output file ka naam
# input_file = 'lastset.csv'
# output_file = 'output_cleaned.csv'

# # Regex patterns
# email_pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
# phone_pattern = re.compile(r'(\+?\d[\d\s().-]{7,}\d)')

# # Corrected with-block with colon and proper indentation
# with open(input_file, mode='r', encoding='utf-8') as infile, \
#      open(output_file, mode='w', newline='', encoding='utf-8') as outfile:

#     reader = csv.DictReader(infile)

#     # Reorder fields: keep all, move 'externalUrl' to last, then add 'email' and 'phone'
#     original_fields = reader.fieldnames.copy()
#     original_fields.remove('externalUrl')
#     fieldnames = original_fields + ['email', 'phone', 'externalUrl']

#     writer = csv.DictWriter(outfile, fieldnames=fieldnames)
#     writer.writeheader()

#     for row in reader:
#         bio_raw = row.get('biography', '')
#         bio_clean = bio_raw.replace('"', '').strip()

#         email_match = email_pattern.search(bio_clean)
#         phone_match = phone_pattern.search(bio_clean)

#         row['biography'] = bio_clean
#         row['email'] = email_match.group(0) if email_match else 'Email not present in bio'
#         row['phone'] = phone_match.group(0) if phone_match else 'Phone not present in bio'

#         # Reorder row for output
#         ordered_row = {key: row.get(key, '') for key in fieldnames}
#         writer.writerow(ordered_row)

# print("✅ External URL last me daal diya gaya. Output saved:", output_file)





# import csv
# import sys
# import os

# def compare_usernames():
#     # Check if files exist
#     if not os.path.exists('data.csv'):
#         print("Error: data.csv file not found")
#         return
#     if not os.path.exists('data.txt'):
#         print("Error: data.txt file not found")
#         return
        
#     # Read usernames from data.csv
#     csv_usernames = set()
#     try:
#         with open('data.csv', 'r', encoding='utf-8-sig') as csv_file:
#             # Print first few lines for debugging
#             first_line = csv_file.readline().strip()
#             print(f"First line of CSV: {first_line}")
#             csv_file.seek(0)  # Reset to beginning
            
#             # Try parsing with csv module
#             csv_reader = csv.reader(csv_file)
#             headers = next(csv_reader)
            
#             # Find the username column index (case insensitive)
#             # Handle BOM character in first column header
#             username_col_index = -1
#             for i, header in enumerate(headers):
#                 clean_header = header.replace('\ufeff', '').lower()
#                 if clean_header == 'username':
#                     username_col_index = i
#                     break
            
#             if username_col_index == -1:
#                 print(f"No 'Username' column found. Available columns: {headers}")
#                 return
                
#             print(f"Using column {username_col_index} ({headers[username_col_index]}) for usernames")
            
#             # Extract usernames
#             for row in csv_reader:
#                 if len(row) > username_col_index:
#                     username = row[username_col_index].strip()
#                     if username:  # Skip empty usernames
#                         csv_usernames.add(username)
            
#             print(f"Found {len(csv_usernames)} usernames in CSV file")
#             if len(csv_usernames) < 5:  # Debug - show them all if there are few
#                 print("CSV usernames:", csv_usernames)
#             else:
#                 # Show a sample
#                 sample = list(csv_usernames)[:5]
#                 print(f"Sample usernames: {sample}")
                
#     except Exception as e:
#         print(f"Error reading CSV file: {e}")
#         return
    
#     # Read names from data.txt
#     txt_names = []
#     try:
#         with open('data.txt', 'r', encoding='utf-8') as txt_file:
#             txt_names = [line.strip() for line in txt_file if line.strip()]
#         print(f"Found {len(txt_names)} names in TXT file")
#         if len(txt_names) < 5:  # Debug - show them all if there are few
#             print("TXT names:", txt_names)
#         else:
#             # Show a sample
#             sample = txt_names[:5]
#             print(f"Sample names: {sample}")
#     except Exception as e:
#         print(f"Error reading TXT file: {e}")
#         return
    
#     # Find names that are not in csv_usernames
#     missing_names = []
#     for name in txt_names:
#         if name not in csv_usernames:
#             missing_names.append(name)
    
#     # Write missing names to a new file
#     if missing_names:
#         try:
#             with open('missing_usernames.txt', 'w', encoding='utf-8') as output_file:
#                 for name in missing_names:
#                     output_file.write(f"{name}\n")
#             print(f"Successfully wrote {len(missing_names)} missing usernames to missing_usernames.txt")
#             if len(missing_names) < 5:  # Debug - show them all if there are few
#                 print("Missing names:", missing_names)
#             else:
#                 # Show a sample
#                 sample = missing_names[:5]
#                 print(f"Sample missing names: {sample}")
#         except Exception as e:
#             print(f"Error writing to output file: {e}")
#     else:
#         print("All usernames from data.txt were found in data.csv")

# if __name__ == "__main__":
#     print("Starting username comparison...")
#     print(f"Working directory: {os.getcwd()}")
#     compare_usernames()





















import pandas as pd

# Convert CSV to Excel
csv_file = 'instagram03data.csv'
excel_file = 'instaprofiles-details.xlsx'

df = pd.read_csv(csv_file)
df.to_excel(excel_file, index=False)

print(f"✅ Conversion complete: {excel_file}")
