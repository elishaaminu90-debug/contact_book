def format_contact(contact, index=None):
    idx = f"{index}. " if index is not None else ""
    return f"{idx}{contact['name']} | {contact['email']} | {contact['phone']} | {contact['category']}"