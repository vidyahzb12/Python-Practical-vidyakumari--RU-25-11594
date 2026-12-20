 # Name: Your Name | Roll No: Your RollNo | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor
import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"[A-Za-z0-9']+", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(c.isupper() for c in paragraph)
lower = sum(c.islower() for c in paragraph)
digits = sum(c.isdigit() for c in paragraph)
spaces = paragraph.count(" ")
special = len(paragraph) - upper - lower - digits - spaces

palins = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
reversed_words = [w[::-1] for w in words]


def mask_email(m):
    e = m.group(0)
    name, domain = e.split("@")
    return name[0] + "*" * (len(name) - 1) + "@" + domain


def mask_phone(m):
    p = m.group(0)
    return "*" * (len(p) - 4) + p[-4:]


masked = re.sub(r"[\w.]+@[\w.]+\.\w+", mask_email, paragraph)
masked = re.sub(r"\b\d{10}\b", mask_phone, masked)

print("\n" + "=" * 50 + "\n TEXT FORENSICS REPORT\n" + "=" * 50)
print(f"Words            : {len(words)}")
print(f"Sentences        : {len(sentences)}")
print(f"Uppercase        : {upper}")
print(f"Lowercase        : {lower}")
print(f"Digits           : {digits}")
print(f"Special symbols  : {special}")
print(f"Spaces           : {spaces}")
print(f"Palindrome words : {palins if palins else 'None'}")
print(f"Reversed words   : {' '.join(reversed_words)}")
print(f"Masked preview   : {masked}")

rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains digit": any(c.isdigit() for c in password),
    "Contains symbol": any(not c.isalnum() and c != " " for c in password),
    "No spaces": " " not in password,
}
score = sum(rules.values())
print("\n" + "=" * 50 + "\n PASSWORD AUDIT\n" + "=" * 50)
for rule, ok in rules.items():
    print(f"[{'PASS' if ok else 'FAIL'}] {rule}")
label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
print(f"Strength score: {score}/5 ({label})")
