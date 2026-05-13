# 🤖 Google Forms to Discord Notifier

A Python automation script that continuously monitors a Google Sheet (linked to a Google Form) and sends a beautifully formatted alert to a Discord channel whenever a new response is submitted.

## 🌟 Features
* **Real-time Polling:** Checks for new submissions automatically.
* **Discord Integration:** Uses Webhooks to send rich embed messages.
* **Secure Setup:** Uses environment variables (`.env`) to keep webhook URLs and credentials safe from public repositories.

---

## 🛠️ Prerequisites
Before running this project, ensure you have the following installed:
* [Python 3.x](https://www.python.org/downloads/) (Make sure to check "Add Python to PATH" during installation)
* A Discord Server with Webhook creation permissions.
* A Google Cloud Project with the **Google Sheets API** and **Google Drive API** enabled.

---

## 🚀 Setup Instructions

### 1. Install Dependencies
Open your terminal, navigate to this project folder, and install the required Python libraries:
```bash
pip install gspread requests python-dotenv
```

### 2. Configure Environment Variables
We use a .env file to store sensitive data. Never upload your .env file to GitHub.

Create a file named exactly .env in the root folder of this project.

Add the following lines (do not put quotation marks around the values):

Code snippet
DISCORD_WEBHOOK_URL=your_discord_webhook_url_here
SHEET_URL=your_full_google_sheet_url_here
3. Google Cloud Authentication
This bot requires a Google Service Account to read the spreadsheet.

Obtain the service_account.json key file from your Google Cloud Console.

Place the service_account.json file in the root directory of this project alongside bot.py.

Open the JSON file and copy the "client_email" address.

CRITICAL STEP: Open your target Google Sheet in your web browser, click Share, and invite that exact email address as a Viewer. Uncheck "Notify people" before sending.

💻 Running the Bot
Once your .env and service_account.json files are in place, open your terminal in the project folder and run:

Bash
python bot.py
(Mac/Linux users may need to use python3 bot.py)

You should see:

Plaintext
Starting Form Notifier...
Checking for updates...
Leave the terminal open. Whenever someone submits the connected Google Form, the bot will trigger and send the data to Discord within 60 seconds.

⚠️ Troubleshooting Common Errors
FileNotFoundError: No such file or directory: 'service_account.json'

Fix: Ensure your Google Cloud key is named exactly service_account.json (check for hidden extensions like .json.txt) and is in the same folder as bot.py. Make sure your terminal is navigated to the correct folder before running the script.

gspread.exceptions.SpreadsheetNotFound

Fix 1: Ensure you actually clicked "Share" on the Google Sheet and added the bot's client_email.

Fix 2: Check your .env file. Ensure there are no quotation marks around your SHEET_URL.

The bot runs but nothing sends to Discord

Fix: Double-check your DISCORD_WEBHOOK_URL in the .env file. If you accidentally copied the channel link instead of the Webhook URL, it will fail silently.
