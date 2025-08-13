import requests
from bs4 import BeautifulSoup
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# Google Sheets setup
scope = ["https://spreadsheets.google.com/feeds",
         "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name('credentials.json', scope)
client = gspread.authorize(creds)
sheet = client.open("Job Listings").sheet1

# Scrape jobs from RemoteOK
URL = "https://remoteok.com/remote-python-jobs"
headers = {"User-Agent": "Mozilla/5.0"}  
response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Find job listings
jobs = soup.find_all("tr", class_="job")  

# Add jobs to Google Sheet
for job in jobs[:5]:  # Limit to first 5 jobs for testing
    title = job.find("h2").text.strip() if job.find("h2") else "No title"
    link = "https://remoteok.com" + job.get("data-href") if job.get("data-href") else "No link"
    sheet.append_row([title, link])

print("Top 5 jobs added to Google Sheet!")
