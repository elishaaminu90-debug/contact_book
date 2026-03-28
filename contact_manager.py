import json
import os
import re

class ContactManager:
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                self.contacts = json.load(f)
        else:
            self.contacts = []

    def save_contacts(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.contacts, f, indent=4, ensure_ascii=False)

    def add_contact(self, name, email, phone, category="General"):
        self.contacts.append({
            "name": name,
            "email": email,
            "phone": phone,
            "category": category
        })
        self.save_contacts()

    def edit_contact(self, index, name=None, email=None, phone=None, category=None):
        if 0 <= index < len(self.contacts):
            if name: self.contacts[index]["name"] = name
            if email: self.contacts[index]["email"] = email
            if phone: self.contacts[index]["phone"] = phone
            if category: self.contacts[index]["category"] = category
            self.save_contacts()

    def delete_contact(self, index):
        if 0 <= index < len(self.contacts):
            self.contacts.pop(index)
            self.save_contacts()

    def search_contacts(self, keyword):
        keyword = keyword.lower()
        return [
            c for c in self.contacts
            if keyword in c["name"].lower() or
               keyword in c["email"].lower() or
               keyword in c["phone"]
        ]

# Optional helpers
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def validate_phone(phone):
    pattern = r'^\+?\d{10,15}$'
    return re.match(pattern, phone)