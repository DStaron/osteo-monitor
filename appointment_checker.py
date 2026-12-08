import os
import re
import requests
import smtplib

from email.mime.text import MIMEText

URL = (
    "https://system.proassist.pl/api/widget/specialist/view/"
    "ps-c775-6f1of/ps-v1425-9i4js/ps-u6811-13nf85/"
    "specializationToken/25018"
    "?dateFrom=2026-12-08"
    "&dateTo=2027-01-12"
    "&redirect=0"
    "&isNavigating=0"
)

response = requests.get(
    URL,
    headers={
        "X-Requested-With": "XMLHttpRequest"
    }
)

html = response.text

print(html)

# Wstępne wyszukiwanie godzin
hours = re.findall(r"\d{2}:\d{2}", html)

interesting = []

for h in hours:
    hh = int(h.split(":")[0])

    if hh >= 12:
        interesting.append(h)

if interesting:

    body = f"""
Znaleziono potencjalnie interesujące godziny:

{', '.join(interesting)}

Sprawdź:
https://osteo-zab.pl/
"""

    msg = MIMEText(body)

    msg["Subject"] = "Osteo Monitor"
    msg["From"] = os.environ["EMAIL_USER"]
    msg["To"] = "justyna.cieplak@onet.pl"

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as smtp:

        smtp.login(
            os.environ["EMAIL_USER"],
            os.environ["EMAIL_PASS"]
        )

        smtp.send_message(msg)
