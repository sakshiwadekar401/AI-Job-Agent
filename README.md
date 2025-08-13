# AI Job Agent

This project is a Python AI agent that scrapes Python job listings from RemoteOK and automatically updates a Google Sheet.  

## How it works
1. Scrapes job title and link from RemoteOK.
2. Saves data to a Google Sheet using Google Sheets API.
3. Can be scheduled to run daily for automatic updates.

**Note:** You need your own `credentials.json` file to connect to Google Sheets.

## Requirements
- Python 3.11+
- Libraries: gspread, oauth2client, requests, beautifulsoup4
