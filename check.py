import re

SIGNS = {
    "Asks for money": r"registration fee|processing fee|security deposit|training fee|pay (rs|₹|inr)",
    "Pressure to act fast": r"urgent|limited seats|within 24 hours|hurry",
    "No proper selection": r"no interview|direct selection|guaranteed (job|internship|placement)",
    "Unofficial contact": r"whatsapp|telegram|@gmail\.com|@yahoo\.com",
}

text = input("Paste the internship message in one line: ").lower()
found = [name for name, pattern in SIGNS.items() if re.search(pattern, text)]

if found:
    print("Be careful. Warning signs:", ", ".join(found))
else:
    print("No common warning signs found. Still verify the company.")
