import json, sqlite3, ollama, pyttsx3
from pypdf import PdfReader

resume = "\n".join(p.extract_text() or "" for p in PdfReader("resume.pdf").pages)
db = sqlite3.connect("agent.db")
db.execute("CREATE TABLE IF NOT EXISTS jobs (company TEXT, role TEXT, UNIQUE(company, role))")

job = input("Paste internship in one line: ")

schema = {"type": "object",
    "properties": {"company": {"type": "string"}, "role": {"type": "string"},
                   "match": {"type": "boolean"}, "reason": {"type": "string"}},
    "required": ["company", "role", "match", "reason"]}

reply = ollama.chat(model="llama3.2", format=schema, messages=[{"role": "user",
    "content": f"Resume:\n{resume}\n\nInternship: {job}\n\n"
               "Does it match the resume? Give a short reason. Use only facts from the resume."}])
result = json.loads(reply.message.content)

text = ("Match. " if result["match"] else "Not a match. ") + result["reason"]
print(text)

if result["match"] and input("Save it? (y/n): ").lower() == "y":
    db.execute("INSERT OR IGNORE INTO jobs VALUES (?, ?)", (result["company"], result["role"]))
    db.commit()

print("Saved jobs:", db.execute("SELECT * FROM jobs").fetchall())
pyttsx3.speak(text)
