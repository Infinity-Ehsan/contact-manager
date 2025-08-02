# 📒 Contact Manager (Python Project)

This is a simple command-line Contact Manager written in Python.  
It allows users to **add**, **search**, **edit**, and **delete** contacts.  
All data is saved locally using a JSON file (`contacts.json`).

---

## 🚀 Features

- ➕ Add new contact with `name`, `phone`, `email`, and `city`
- 📋 Show all contacts (sorted by name)
- ✏️ Edit or update existing contacts
- 🗑️ Delete contacts by name, phone, or email
- 🔍 Search contacts by name, phone, or email
- 💾 Automatically saves changes to `contacts.json`

---

## 🛠️ How to Run

```bash
python contact_manager.py
```

## Project structure

Note: The `contacts.json` file will be automatically created after you add your first contact.

contact-manager/
├── contact_manager.py     # Main script  
├── contacts.json          # Automatically created on first save  
├── .gitignore             # Ignores JSON and cache files  
└── README.md              # This file
