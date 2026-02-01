# 📋 Task Manager

A simple and efficient command-line task manager developed in Python. This project allows you to manage your daily tasks with an intuitive interface and essential features.

## 🎯 Description

The **Task Manager** is a console application that allows you to:
- Add new tasks to your list
- Mark tasks as completed
- Modify the name of an existing task
- Delete tasks from your list
- Display all your tasks with their status

Each task has a unique identifier (ID) starting from 0, and a status indicating whether it is "To do" or "Completed".

## 📁 Project Structure

```
gestionnaire-taches/
├── src/
│   └── taches.py          # Main source code
├── data/                  # Data folder (backup files)
├── config/                # Configuration folder
└── README.md              # Project documentation
```

## 🚀 Installation

### Prerequisites

- Python 3.x installed on your system

### Installation

1. Clone or download the project
2. Navigate to the project folder:
   ```bash
   cd gestionnaire-taches
   ```
3. No external dependencies are required - the project uses only Python's standard library

## 💻 Usage

### Launch the application

```bash
python src/taches.py
```

### Available commands

Once the application is launched, you can use the following commands:

| Command | Description | Example |
|---------|-------------|---------|
| `+` | Add a new task | Enter the task name |
| `-` | Mark a task as completed | Enter the task ID |
| `a` | Display all tasks | No additional input required |
| `s` | Delete a task | Enter the task ID to delete |
| `m` | Modify a task name | Enter the ID then the new name |
| `q` | Quit the application | No additional input required |

### Usage example

```
Available commands: 
+ : Add a task to the manager 
- : Mark a task as completed
a : Display the task list
s : Delete a task from the manager
m : Modify or change a task name
q : Quit the manager

Enter a command: +
Enter the task name: Go grocery shopping

           HERE IS YOUR TASK LIST TO COMPLETE: 
0 -> Go grocery shopping: To do

Enter a command: +
Enter the task name: Review Python

           HERE IS YOUR TASK LIST TO COMPLETE: 
0 -> Go grocery shopping: To do
1 -> Review Python: To do

Enter a command: -
Enter the id of the task you want to mark as completed: 0
Task 'Go grocery shopping' completed

           HERE IS YOUR TASK LIST TO COMPLETE: 
0 -> Go grocery shopping: Completed
1 -> Review Python: To do
```

## 🏗️ Code Architecture

### `Taches` Class

The main `Taches` class manages all task operations:

#### Attributes
- `self.taches` : List containing task names
- `self.etat` : List containing the state of each task (True = completed, False = to do)

#### Methods

##### `__init__(self)`
Initializes a new instance of the manager with empty lists.

##### `ajouter(self, nom)`
Adds a new task to the list.
- **Parameter** : `nom` (str) - The name of the task to add
- **Effect** : Adds the task with "To do" status (False)

##### `is_id_valid(self, id)`
Checks if a task ID is valid.
- **Parameter** : `id` (int) - The task identifier
- **Returns** : `True` if the ID is valid, `False` otherwise
- **Effect** : Displays "ID invalide" if the ID is not valid

##### `terminer(self, id)`
Marks a task as completed.
- **Parameter** : `id` (int) - The identifier of the task to complete
- **Effect** : Changes the task status to "Completed" (True)

##### `modifier(self, id, nouveau_nom)`
Modifies the name of an existing task.
- **Parameters** :
  - `id` (int) - The identifier of the task to modify
  - `nouveau_nom` (str) - The new task name
- **Effect** : Replaces the old name with the new name

##### `afficher(self)`
Displays all tasks with their status.
- **Display format** : `ID -> Task name: Status`
- **Possible statuses** : "To do" or "Completed"

##### `supprimer(self, id)`
Deletes a task from the list.
- **Parameter** : `id` (int) - The identifier of the task to delete
- **Effect** : Removes the task and its associated state

## 🔄 Execution Flow

1. **Initialization** : Creation of an instance of the `Taches` class
2. **Menu display** : Presentation of available commands
3. **Main loop** : 
   - Wait for a user command
   - Execute the corresponding action
   - Display the result
   - Return to waiting for a new command
4. **Exit** : Command `q` to quit the application

## 📝 Important Notes

- Task IDs start at 0
- IDs are automatically reassigned after deletion (subsequent IDs don't change)
- A task's status is displayed next to its name
- All commands (except `q`) automatically display the updated list

## 🐛 Error Handling

- **Invalid ID** : If you enter an ID that doesn't exist, an error message is displayed
- **Invalid command** : If you enter an unrecognized command, a message prompts you to try again

## 🔮 Possible Improvements

- Save tasks to a file (JSON, CSV, etc.)
- Automatically load tasks on startup
- Add due dates
- Task priorities
- Task filtering (display only tasks to do, or only completed ones)
- Task search
- Graphical user interface (GUI)
- Export tasks to text or PDF format

## 📄 License

This project is free to use for educational and personal purposes.

## 👤 Author

Project developed as part of Python learning.

---

**Version** : 1.0  
**Last updated** : 2026
