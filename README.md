# Todo List Manager 

A simple Todo List Manager demonstrating best practices in software testing and CI/CD.

## Project Overview

This project demonstrates:
- 6 core functions for task management
- Comprehensive unit tests (36 tests)
- Integration tests (14 tests)

## Project Structure

```
todo-list-cicd/
├── todo_list.py          # Main TodoListManager class
├── test_unit.py          # Unit tests (36 tests)
├── test_integration.py   # Integration tests (14 tests)
├── .github/
│   └── workflows/
│       ├── pr-tests.yml       # PR workflow (unit tests only)
│       └── master-tests.yml   # Master workflow (all tests)
├── requirements.txt      # Dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Core Features

### TodoListManager Class

The `TodoListManager` class provides 6 essential functions:

1. **`add_task(title: str) -> int`**
   - Add a new task to the list
   - Returns the task ID
   - Validates that title is not empty

2. **`remove_task(task_id: int) -> bool`**
   - Remove a task by its ID
   - Returns True on success
   - Raises ValueError if task doesn't exist

3. **`complete_task(task_id: int) -> bool`**
   - Mark a task as completed
   - Returns True on success
   - Raises ValueError if task doesn't exist

4. **`get_all_tasks() -> List[Dict]`**
   - Get all tasks (completed and pending)
   - Returns list of task dictionaries

5. **`get_pending_tasks() -> List[Dict]`**
   - Get only incomplete tasks
   - Returns list of pending task dictionaries

6. **`search_tasks(keyword: str) -> List[Dict]`**
   - Search tasks by keyword (case-insensitive)
   - Returns list of matching tasks
   - Validates that keyword is not empty

### Task Structure

Each task is a dictionary with:
```python
{
    'id': int,           # Unique task ID
    'title': str,        # Task description
    'completed': bool    # Completion status
}
```

## Testing Strategy

### Unit Tests (36 tests)
Located in `test_unit.py`, these tests verify each function works correctly in isolation:

- **TestAddTask** (7 tests): Validates task creation, ID assignment, input validation
- **TestRemoveTask** (6 tests): Tests deletion logic, error handling
- **TestCompleteTask** (5 tests): Verifies completion marking
- **TestGetAllTasks** (5 tests): Tests retrieval of all tasks
- **TestGetPendingTasks** (5 tests): Tests filtering of pending tasks
- **TestSearchTasks** (8 tests): Tests search functionality, case sensitivity

### Integration Tests (14 tests)
Located in `test_integration.py`, these tests verify functions work together correctly:

- **TestAddAndRetrieveWorkflow** (2 tests): Adding + retrieving workflows
- **TestCompleteWorkflow** (2 tests): Complex completion scenarios
- **TestRemoveWorkflow** (2 tests): Removal with other operations
- **TestSearchWorkflow** (3 tests): Search with various operations
- **TestComplexWorkflow** (2 tests): Realistic daily usage scenarios
- **TestEdgeCases** (3 tests): Boundary conditions and edge cases

**Total: 50 comprehensive tests**

## CI/CD Workflows

### Pull Request Workflow (`pr-tests.yml`)
**Trigger:** Any pull request to `master` or `main`

**Tests Run:** Unit tests only (36 tests)

**Purpose:** Quick feedback for developers

**Duration:** ~10-15 seconds

### Master Branch Workflow (`master-tests.yml`)
**Trigger:** Every commit to `master` or `main`

**Tests Run:** Unit + Integration tests (50 tests)

**Purpose:** Comprehensive validation before deployment

**Duration:** ~20-30 seconds

## Usage Examples

### Basic Usage

```python
from todo_list import TodoListManager

# Create manager
manager = TodoListManager()

# Add tasks
task1_id = manager.add_task("Buy groceries")
task2_id = manager.add_task("Write report")
task3_id = manager.add_task("Call dentist")

# Complete a task
manager.complete_task(task1_id)

# Get all tasks
all_tasks = manager.get_all_tasks()
print(f"Total tasks: {len(all_tasks)}")

# Get only pending tasks
pending = manager.get_pending_tasks()
print(f"Pending tasks: {len(pending)}")

# Search tasks
results = manager.search_tasks("report")
print(f"Found: {results[0]['title']}")

# Remove a task
manager.remove_task(task3_id)
```

### Advanced Workflow

```python
# Add categorized tasks using prefixes
manager.add_task("Work: Finish presentation")
manager.add_task("Work: Review code")
manager.add_task("Personal: Buy gift")
manager.add_task("Personal: Call mom")

# Find all work tasks
work_tasks = manager.search_tasks("work")
print(f"Work tasks: {len(work_tasks)}")

# Complete all work tasks
for task in work_tasks:
    manager.complete_task(task['id'])

# Check progress
all_tasks = manager.get_all_tasks()
pending = manager.get_pending_tasks()
completion_rate = (len(all_tasks) - len(pending)) / len(all_tasks) * 100
print(f"Completion rate: {completion_rate:.1f}%")
```

## Running Tests Locally

### Run unit tests only:
```bash
python -m unittest test_unit.py -v
```

### Run integration tests only:
```bash
python -m unittest test_integration.py -v
```

### Run all tests:
```bash
python -m unittest discover -s . -p 'test_*.py' -v
```

### Expected Output:
```
Ran 50 tests in 0.010s

OK
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/pauad1/todo-list.git
cd todo-list-cicd
```

2. Run tests:
```bash
python -m unittest discover -v
```
