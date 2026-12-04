# Personal Journal Manager

A Python console application that lets users create, view, search, and delete personal journal entries. The program saves journal entries in a text file and uses Object-Oriented Programming, file handling, and exception handling.

## Features

- Add a new journal entry
- Automatically save the current date and time with each entry
- View all saved journal entries
- Search entries using a keyword, date, or time
- Delete all journal entries after confirmation
- Handle missing-file errors using exception handling
- Exit the program

## Requirements

- Python 3.x

No external libraries or packages are required.

## How to Run

1. Save the Python code in a file, for example:

   ```bash
   journal_manager.py
   ```

2. Open a terminal or command prompt.

3. Run the program using:

   ```bash
   python journal_manager.py
   ```

   On some systems, you may need to use:

   ```bash
   python3 journal_manager.py
   ```

## Main Menu

| Option | Description |
|---|---|
| `1` | Add a new journal entry |
| `2` | View all journal entries |
| `3` | Search for an entry |
| `4` | Delete all journal entries |
| `5` | Exit the program |
| Any other value | Shows an invalid-option message |

## Journal File

The program saves entries in a file named:

```text
journal.txt
```

This file is created automatically when the user adds the first journal entry.

Each entry is stored in this format:

```text
2026-12-04 12:57:30
Today I learned Python file handling.

```

## OOP Concept

The program uses a class called `JournalManager`.

| Part | Purpose |
|---|---|
| `__init__()` | Initializes the journal file name |
| `self.filename` | Stores the name of the journal file |
| `add_entry()` | Adds a new journal entry |
| `view_entries()` | Displays all journal entries |
| `search_entry()` | Searches entries by keyword, date, or time |
| `delete_all_entries()` | Deletes all journal entries after confirmation |

An object is created using:

```python
journal = JournalManager()
```

## File Handling

The program uses Python’s built-in `open()` function with the `with` statement.

| File Mode | Purpose |
|---|---|
| `"a"` | Appends new entries without deleting old entries |
| `"r"` | Reads entries from the journal file |
| `"w"` | Opens the file for writing and removes existing content |

Using `with open()` ensures that the file is automatically closed after the block finishes. Python’s `open()` function is the standard way to open files for reading and writing. [47][48][52]

## Option 1: Add New Entry

The user types a journal entry. The program saves:

- Current date and time
- Journal entry text
- A blank line for separation

Example:

```text
Enter your journal entry:
Today I learned about Python file handling.

Entry added successfully!
```

The current date and time are generated using:

```python
datetime.now().strftime("%Y-%m-%d %H:%M:%S")
```

The `datetime` module provides date and time classes, and `strftime()` formats a date or time object into a string. [44][46]

## Option 2: View All Entries

The program reads the complete `journal.txt` file and displays all saved entries.

If the file is empty, it displays:

```text
No journal entries found!
```

If the file does not exist, it displays:

```text
Error!: Journal file does not exist!. Please add an entry first.
```

## Option 3: Search For An Entry

The user enters a keyword, date, or time. The program searches both the date-time line and the journal-entry line.

Examples:

```text
Enter keyword, date, or time to search: python
```

or

```text
Enter keyword, date, or time to search: 2026-12-04
```

The search is case-insensitive because both the search text and file content are converted to lowercase using `.lower()`.

If no matching entry is found, the program displays:

```text
No entries found for: python
```

## Option 4: Delete All Entries

The program first checks whether the journal file contains any entries.

If entries exist, it asks for confirmation:

```text
Are you sure you want to delete all entries?:
1. yes
2. no
Enter option:
```

- Selecting `1` opens the file in `"w"` mode and deletes all contents.
- Selecting `2` cancels the deletion.
- Any other option displays an invalid message.

If there are no entries, the program displays:

```text
No journal entries Available!
```

## Exception Handling

The program uses `try` and `except` blocks to handle errors.

| Exception | Handled Situation |
|---|---|
| `FileNotFoundError` | The journal file does not exist when viewing or searching |
| `Exception` | Other unexpected file or input errors |

Python’s `try` and `except` structure allows a program to respond to errors instead of stopping unexpectedly. `FileNotFoundError` is a file-system-related error that can occur when a file cannot be found. [45][49]

## Important Notes

- The program does not currently support deleting one specific journal entry.
- The search function assumes each journal entry has three lines: date-time, entry text, and a blank line.
- If a journal entry contains multiple lines, the search function may not display the complete entry correctly.
- Opening the file in `"w"` mode permanently deletes all existing journal entries.
- The journal file remains on the computer after the program exits.

## Future Improvements

- Add an option to delete a single journal entry
- Save each entry with a unique ID
- Edit an existing journal entry
- Validate empty journal entries
- Search by entry number
- Export journal entries to another file
- Add password protection for private journals

## License

This project is for educational purposes.
