
# Personal Journal Manager (Python File Handling Project)

## 📌 Project Overview
The **Personal Journal Manager** is a simple Python-based console application that allows users to manage their personal journal entries using file handling concepts.  
This project demonstrates how to **create, read, search, and delete data from files** in Python.

It is suitable for beginners learning:
- File Handling
- Classes & Objects
- Exception Handling
- Menu-driven programs

---

## 🛠️ Technologies Used
- **Programming Language:** Python 3
- **Core Concepts:**  
  - File Handling (`open`, `read`, `write`)  
  - OOP (Class & Methods)  
  - Exception Handling  
  - Date & Time module

---

## 📂 Project Features

### 1️⃣ Add a New Entry
- Allows the user to write a journal entry.
- Automatically saves the entry with the **current date and time**.
- Data is appended to a text file (`journal.txt`).

### 2️⃣ View All Entries
- Displays all saved journal entries.
- Entries are shown in a numbered list.
- Handles the case when the journal file does not exist.

### 3️⃣ Search for an Entry
- User can search for specific entries using a **keyword**.
- Matching results are displayed clearly.
- Case-insensitive search is supported.

### 4️⃣ Delete All Entries
- Deletes all journal entries after user confirmation.
- Prevents accidental deletion by asking **yes/no confirmation**.

### 5️⃣ Exit Program
- Safely exits the application with a goodbye message.

---

## 🧩 Code Structure

### Class: `JournalManager`
| Method Name | Description |
|------------|-------------|
| `__init__()` | Initializes the journal file |
| `add_entry()` | Adds a new journal entry |
| `view_entries()` | Displays all entries |
| `search_entries()` | Searches entries by keyword |
| `delete_entries()` | Deletes all entries |

---

## ▶️ How to Run the Program

1. Make sure Python is installed on your system.
2. Save the Python file as `journal_manager.py`
3. Open terminal or command prompt.
4. Run the command:
   ```bash
   python journal_manager.py
   ```

---

## 📌 Sample Menu Output

```
Welcome to Personal Journal Manager!

Please Select an Option:
1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit
```

---

## 📄 Sample Journal Entry Format

```
[2025-12-27 16:45:12] Today I learned Python file handling.
```

---

## 🎯 Learning Outcomes
- Understanding file operations in Python
- Using classes for better code organization
- Handling errors gracefully
- Building menu-driven applications

---

## ✅ Conclusion
This project is a beginner-friendly implementation of file handling in Python.  
It can be further extended by adding:
- User authentication
- Separate files per user
- GUI or Web interface

---

### 👨‍💻 Developed By
**Kripal K Prajapati**  
Python File Handling Project

---
