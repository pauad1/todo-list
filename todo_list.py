# Updated Todo List Manager
"""
Todo List Manager
A simple todo list manager with 6 core functions in a single class.
"""

from typing import List, Dict


class TodoListManager:
    """
    A simple todo list manager with 6 core functions:
    1. add_task - Add a new task to the list
    2. remove_task - Remove a task by ID
    3. complete_task - Mark a task as completed
    4. get_all_tasks - Get all tasks
    5. get_pending_tasks - Get only incomplete tasks
    6. search_tasks - Search tasks by keyword
    """
    
    def __init__(self):
        """Initialize the todo list manager."""
        self.tasks: Dict[int, Dict[str, any]] = {}
        self.next_id = 1
    
    def add_task(self, title: str) -> int:
        """
        Add a new task to the list.
        
        Args:
            title: The title/description of the task
            
        Returns:
            The ID of the newly created task
            
        Raises:
            ValueError: If title is empty or only whitespace
        """
        if not title or title.strip() == "":
            raise ValueError("Task title cannot be empty")
        
        task_id = self.next_id
        self.tasks[task_id] = {
            'id': task_id,
            'title': title.strip(),
            'completed': False
        }
        self.next_id += 1
        return task_id
    
    def remove_task(self, task_id: int) -> bool:
        """
        Remove a task by its ID.
        
        Args:
            task_id: The ID of the task to remove
            
        Returns:
            True if task was removed successfully
            
        Raises:
            ValueError: If task with given ID doesn't exist
        """
        if task_id not in self.tasks:
            raise ValueError(f"Task with ID {task_id} not found")
        
        del self.tasks[task_id]
        return True
    
    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as completed.
        
        Args:
            task_id: The ID of the task to complete
            
        Returns:
            True if task was marked as completed
            
        Raises:
            ValueError: If task with given ID doesn't exist
        """
        if task_id not in self.tasks:
            raise ValueError(f"Task with ID {task_id} not found")
        
        self.tasks[task_id]['completed'] = True
        return True
    
    def get_all_tasks(self) -> List[Dict[str, any]]:
        """
        Get all tasks.
        
        Returns:
            List of all task dictionaries
        """
        return list(self.tasks.values())
    
    def get_pending_tasks(self) -> List[Dict[str, any]]:
        """
        Get only pending (not completed) tasks.
        
        Returns:
            List of task dictionaries that are not completed
        """
        return [task for task in self.tasks.values() if not task['completed']]
    
    def search_tasks(self, keyword: str) -> List[Dict[str, any]]:
        """
        Search tasks by keyword in title (case-insensitive).
        
        Args:
            keyword: The keyword to search for
            
        Returns:
            List of task dictionaries matching the keyword
            
        Raises:
            ValueError: If keyword is empty
        """
        if not keyword or keyword.strip() == "":
            raise ValueError("Search keyword cannot be empty")
        
        keyword_lower = keyword.strip().lower()
        return [task for task in self.tasks.values() 
                if keyword_lower in task['title'].lower()]
