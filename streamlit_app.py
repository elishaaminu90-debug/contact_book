import streamlit as st
from contact_manager import ContactManager, validate_email, validate_phone
from utils import format_contact

st.set_page_config(page_title="Contact Book", page_icon="📇")
st.title("📇 Contact Book")

manager = ContactManager()

st.subheader("Add Contact")
name = st.text_input("Name", key="name")
email = st.text_input("Email", key="email")
phone = st.text_input("Phone", key="phone")
category = st.text_input("Category (optional)", key="category")

if st.button("Add Contact"):
    if not name or not email or not phone:
        st.error("Name, Email, and Phone are required!")
    elif not validate_email(email):
        st.error("Invalid email format!")
    elif not validate_phone(phone):
        st.error("Invalid phone number!")
    else:
        manager.add_contact(name, email, phone, category or "General")
        st.success("Contact added!")

st.subheader("All Contacts")
for i, c in enumerate(manager.contacts):
    st.write(format_contact(c, i))
    col1, col2 = st.columns(2)
    if col1.button("Edit", key=f"edit{i}"):
        st.info(f"Editing feature coming soon for {c['name']}")
    if col2.button("Delete", key=f"del{i}"):
        manager.delete_contact(i)
        st.warning(f"Deleted {c['name']}")
        st.experimental_rerun()

st.subheader("Search Contacts")
search_term = st.text_input("Search by name, email, or phone", key="search")
if search_term:
    results = manager.search_contacts(search_term)
    if results:
        for c in results:
            st.write(format_contact(c))
    else:
        st.info("No contacts found!")