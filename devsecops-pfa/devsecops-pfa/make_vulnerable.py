"""Demo only: injects 3 flaws so the pipeline blocks. Run on a separate branch."""
from pathlib import Path

app = Path("app/app.py")
code = app.read_text()
# 1. SQL injection
code = code.replace(
    '"SELECT id, title FROM tasks WHERE title LIKE ?", (f"%{q}%",)',
    'f"SELECT id, title FROM tasks WHERE title LIKE \'%{q}%\'"',
)
# 2. Hard-coded secret (fake value, split so this script is not flagged)
code += '\nAPI_KEY = "' + "sk_demo_" + "9fQ2mZ7xLp4RtV8nKc3WbY6hJd1sGa5e" + '"\n'
app.write_text(code)
# 3. Vulnerable dependency
with open("app/requirements.txt", "a") as f:
    f.write("urllib3==1.26.4\n")
print("Vulnerabilities injected.")
