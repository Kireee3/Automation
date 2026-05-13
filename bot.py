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

# 1. Authenticate with Google Sheets
gc = gspread.service_account(filename='service_account.json') 
sh = gc.open_by_url(SHEET_URL) 
worksheet = sh.sheet1

def send_to_discord(name, section, score):
    """Sends a formatted notification to Discord with name, section, and score."""
    data = {
        "content": "📝 **New Quiz Result Submitted!**",
        "embeds": [
            {
                "title": "Quiz Overview",
                "color": 3447003, # Deep Blue
                "fields": [
                    {"name": "Student Name", "value": name, "inline": True},
                    {"name": "Section", "value": section, "inline": True},
                    {"name": "Final Score", "value": score, "inline": False}
                ],
                "footer": {"text": "Automated via Python Notifier | CSE3M"}
            }
        ]
    }
    
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code == 204:
        print(f"Successfully sent score for {name}!")
    else:
        print(f"Discord error: {response.status_code}")

# 2. The Automation Loop (Polling)
print("Starting Form Notifier...")

# TIP: To see old submissions in Discord immediately, change the line below to:
# last_processed_row = 0
try:
    last_processed_row = len(worksheet.get_all_values())
    print(f"Initial sync complete. Monitoring starting from row {last_processed_row + 1}...")
except Exception as e:
    print(f"Initial sync failed: {e}")
    last_processed_row = 0

while True:
    try:
        current_data = worksheet.get_all_values()
        current_row_count = len(current_data)
        
        if current_row_count > last_processed_row:
            for i in range(last_processed_row, current_row_count):
                new_entry = current_data[i]
                
                name = str(new_entry[1]).strip() if len(new_entry) > 1 else ""
                section = str(new_entry[2]).strip() if len(new_entry) > 2 else ""
                answer = str(new_entry[3]).strip() if len(new_entry) > 3 else ""
                
                # --- UPDATED CALCULATE POINTS ---
                total_points = 0
                
                # 1. Section (4 pts) - Based on Screenshot 2026-05-13 at 2.18.54 PM.png
                # Both BSCS-3A and BSCS-3B are correct
                if section in ["BSCS-3A", "BSCS-3B"]:
                    total_points += 4
                    
                # 2. Quiz question (2 pts)
                if answer == "2":
                    total_points += 2
                
                final_score = f"{total_points} / 6"
                
                send_to_discord(name, section, final_score)
                
            last_processed_row = current_row_count
            
        print("Checking for updates...")
        time.sleep(60) 
        
    except Exception as e:
        print(f"An error occurred in the loop: {e}")
        time.sleep(60)