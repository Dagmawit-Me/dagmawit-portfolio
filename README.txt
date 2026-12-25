DAGMAWIT MEKURIA PORTFOLIO

RUN ON YOUR COMPUTER (Windows):
1. Install Python 3 from https://www.python.org/downloads/
2. Extract this ZIP folder.
3. Open the extracted folder in Visual Studio Code or PowerShell.
4. Run: py -m pip install -r requirements.txt
5. Run: py app.py
6. Open: http://127.0.0.1:5000

The contact form saves messages in portfolio.db.
The Download CV link expects this file:
static/files/Dagmawit-Mekuria-CV.pdf

IMPORTANT:
Place your real CV PDF in that folder and give it the exact filename above.
Replace the sample education/experience/skills text with accurate details before publishing.
Do not publish private details such as your home address.
This package is for local testing. Public deployment needs hosting configuration and a secure production secret key.

RENDER HOSTING:
- Upload the extracted project files to a GitHub repository.
- In Render choose New > Web Service and connect that repository.
- Runtime: Python 3
- Build Command: pip install -r requirements.txt
- Start Command: gunicorn app:app
- Choose Free to test.
NOTE: Free web services can restart and their local SQLite file may not be permanent.
Do not rely on SQLite here for important contact submissions without persistent storage.
