import gspread
import requests
import time
import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# --- Configuration ---
WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK_URL')
SHEET_URL = os.getenv('SHEET_URL')

# 1. Authenticate with Google Sheets using your JSON key
# (Using the absolute path since we know it works perfectly for your setup)
gc = gspread.service_account(filename=r'C:\GitHub\Automation\service_account.json')
sh = gc.open_by_url(SHEET_URL) 
worksheet = sh.sheet1

def send_to_discord(name, message):
    """Sends a rich embed message to Discord."""
    data = {
        "content": "🔔 **New Form Submission!**",
        "embeds": [
            {
                "title": "Submission Details",
                "color": 5814783, # Discord Blurple
                "fields": [
                    {"name": "Name", "value": name, "inline": True},
                    {"name": "Message", "value": message, "inline": False}
                ]
            }
        ]
    }
    
    # Send the HTTP POST request to Discord
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code == 204:
        print("Successfully sent to Discord!")
    else:
        print(f"Failed to send: {response.status_code}")

# 2. The Automation Loop (Polling)
print("Starting Form Notifier...")

# Get initial row count so we don't spam old messages
last_processed_row = len(worksheet.get_all_values())

while True:
    try:
        current_data = worksheet.get_all_values()
        current_row_count = len(current_data)
        
        # If the sheet has more rows than before, we have new submissions!
        if current_row_count > last_processed_row:
            for i in range(last_processed_row, current_row_count):
                new_entry = current_data[i]
                
                # Assuming Col A is Timestamp, Col B is Name, Col C is Message
                # Lists are 0-indexed, so Name is index 1, Message is index 2
                name = new_entry[1] 
                message = new_entry[2]
                
                send_to_discord(name, message)
                
            # Update our tracker
            last_processed_row = current_row_count
            
        print("Checking for updates...")
        time.sleep(60) # Pause for 60 seconds before checking again
        
    except Exception as e:
        print(f"An error occurred: {e}")
        time.sleep(60)