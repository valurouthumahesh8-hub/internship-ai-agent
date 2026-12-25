import ollama
from pypdf import PdfReader

resume = "\n".join(p.extract_text() or "" for p in PdfReader("resume.pdf").pages)
company = input("Company name: ")
role = input("Role and required skills: ")

reply = ollama.chat(model="llama3.2", messages=[{"role": "user", "content":
    f"Resume:\n{resume}\n\nWrite a cover letter under 150 words for {role} at {company}. "
    "Use only facts from the resume. Do not invent experience."}])

letter = reply.message.content
print(letter)

name = "".join(c for c in company if c.isalnum()) or "company"
with open(f"cover_{name}.txt", "w") as f:
    f.write(letter)
print(f"Saved as cover_{name}.txt")
