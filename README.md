# 📚 Student Management System (V10.0)

A simple, beginner-friendly **command-line Student Management System** written in pure Python. It stores student records in memory and lets you add, delete, modify, and view student information through an interactive menu — no external libraries or database required.

---

## ✨ Features

- ➕ **Add Student** — record a student's name, gender, and phone number
- 🗑️ **Delete Student** — remove a student by their ID number
- ✏️ **Modify Student** — update an existing student's name, gender, and phone
- 📋 **View All Students** — display every stored record in a neat table
- 🚪 **Safe Exit** — asks for confirmation before quitting
- 🧩 **Zero dependencies** — runs on the Python standard library only

---

## 🛠️ Requirements

| Requirement | Version |
|-------------|---------|
| Python      | 3.x (3.6+) |

No third-party packages are needed.

---

## 🚀 Getting Started

### 1. Clone or download

```bash
git clone https://github.com/<your-username>/student-management-system.git
cd student-management-system
```

### 2. Run the program

```bash
python "Python Design - Xióng Yīng (雄英) - CST 1 - 2515250159.py"
```

> 💡 **Tip:** You can rename the file to `student_management_system.py` for easier execution.

---

## 🖥️ Usage

When you start the program, you'll see the main menu:

```
==============================
Student Management System V10.0
1. Add Student Information
2. Delete Student Information
3. Edit Student Information
4. Query all student information
0. Exit the system
==============================
Please enter the number corresponding to the function:
```

Enter the number of the action you want to perform and follow the prompts.

### Example Session

```
Please enter the number corresponding to the function: 1
Please enter the new students name: Alice
Please enter the new students gender: F
Please enter the new student phone number: 13800000000
Added successfully!

Please enter the number corresponding to the function: 4
Student information is as follows:
==============================
No.    Name    Gender    Phone Number
1   Alice    F    13800000000

Please enter the number corresponding to the function: 0
Are you sure you want to quit? (Yes or No): yes
Thank you for using this program!
```

---

## 📂 Code Structure

The program is organized into small, single-purpose functions:

| Function              | Purpose                                          |
|-----------------------|--------------------------------------------------|
| `print_menu()`        | Displays the main menu                           |
| `add_stu_info()`      | Prompts for and appends a new student record     |
| `del_stu_info(student)` | Deletes a student by their 1-based ID          |
| `modify_stu_info()`   | Edits an existing student's details              |
| `show_stu_info()`     | Prints all student records as a table            |
| `main()`              | Loops through the menu and dispatches actions    |

### Data Model

Each student is stored as a `dict` inside the global `stu_info` list:

```python
{
    'name': 'Alice',
    'sex': 'F',
    'phone': '13800000000'
}
```

---

## ⚠️ Known Limitations

This is a learning project, so a few edge cases are not yet handled:

- ❌ **No input validation** — entering a non-numeric ID will raise a `ValueError`
- ❌ **No bounds checking** — deleting or modifying a non-existent ID raises an `IndexError`
- ❌ **No duplicate detection** — the same student can be added multiple times
- ❌ **No persistence** — all data is lost when the program exits (in-memory only)
- ❌ **No phone number format check** — any string is accepted

---

## 🗺️ Roadmap / Possible Improvements

- [ ] Add input validation and graceful error handling
- [ ] Persist data to a JSON or CSV file
- [ ] Add a search function by name or phone
- [ ] Support sorting and pagination for large lists
- [ ] Replace `dict` records with a `Student` class or `dataclass`
- [ ] Add unit tests with `pytest`

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Xióng Yīng (雄英)**
- Course: CST 1
- Student ID: 2515250159

---

## ⭐ Acknowledgements

Built as part of a Python programming design assignment. Feel free to fork, improve, and learn from it!
