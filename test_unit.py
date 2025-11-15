"""
Unit tests for Todo List Manager.
Tests each of the 6 core functions individually.
"""

import unittest
from todo_list import TodoListManager


class TestAddTask(unittest.TestCase):
    """Test the add_task function."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_add_task_returns_id(self):
        """Test that add_task returns an integer ID."""
        task_id = self.manager.add_task("Buy groceries")
        self.assertIsInstance(task_id, int)
        self.assertEqual(task_id, 1)
    
    def test_add_task_increments_id(self):
        """Test that task IDs increment correctly."""
        id1 = self.manager.add_task("Task 1")
        id2 = self.manager.add_task("Task 2")
        id3 = self.manager.add_task("Task 3")
        self.assertEqual(id1, 1)
        self.assertEqual(id2, 2)
        self.assertEqual(id3, 3)
    
    def test_add_task_stores_title(self):
        """Test that task title is stored correctly."""
        task_id = self.manager.add_task("Write report")
        tasks = self.manager.get_all_tasks()
        self.assertEqual(tasks[0]['title'], "Write report")
    
    def test_add_task_trims_whitespace(self):
        """Test that extra whitespace is removed from title."""
        task_id = self.manager.add_task("  Clean room  ")
        tasks = self.manager.get_all_tasks()
        self.assertEqual(tasks[0]['title'], "Clean room")
    
    def test_add_task_empty_title_raises_error(self):
        """Test that empty title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.manager.add_task("")
        self.assertIn("cannot be empty", str(context.exception))
    
    def test_add_task_whitespace_only_raises_error(self):
        """Test that whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")
    
    def test_add_task_not_completed_by_default(self):
        """Test that new tasks are not completed by default."""
        task_id = self.manager.add_task("New task")
        tasks = self.manager.get_all_tasks()
        self.assertFalse(tasks[0]['completed'])


class TestRemoveTask(unittest.TestCase):
    """Test the remove_task function."""
    
    def setUp(self):
        self.manager = TodoListManager()
        self.id1 = self.manager.add_task("Task 1")
        self.id2 = self.manager.add_task("Task 2")
        self.id3 = self.manager.add_task("Task 3")
    
    def test_remove_task_returns_true(self):
        """Test that remove_task returns True on success."""
        result = self.manager.remove_task(1)
        self.assertTrue(result)
    
    def test_remove_task_deletes_task(self):
        """Test that removed task is no longer in the list."""
        self.manager.remove_task(2)
        tasks = self.manager.get_all_tasks()
        task_ids = [task['id'] for task in tasks]
        self.assertNotIn(2, task_ids)
        self.assertEqual(len(tasks), 2)
    
    def test_remove_nonexistent_task_raises_error(self):
        """Test that removing non-existent task raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.manager.remove_task(999)
        self.assertIn("not found", str(context.exception))
    
    def test_remove_first_task(self):
        """Test removing the first task."""
        self.manager.remove_task(1)
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0]['id'], 2)
    
    def test_remove_last_task(self):
        """Test removing the last task."""
        self.manager.remove_task(3)
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        task_ids = [task['id'] for task in tasks]
        self.assertEqual(task_ids, [1, 2])
    
    def test_remove_all_tasks(self):
        """Test removing all tasks leaves empty list."""
        self.manager.remove_task(1)
        self.manager.remove_task(2)
        self.manager.remove_task(3)
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 0)


class TestCompleteTask(unittest.TestCase):
    """Test the complete_task function."""
    
    def setUp(self):
        self.manager = TodoListManager()
        self.id1 = self.manager.add_task("Task to complete")
        self.id2 = self.manager.add_task("Another task")
    
    def test_complete_task_returns_true(self):
        """Test that complete_task returns True on success."""
        result = self.manager.complete_task(1)
        self.assertTrue(result)
    
    def test_complete_task_marks_completed(self):
        """Test that task is marked as completed."""
        self.manager.complete_task(1)
        tasks = self.manager.get_all_tasks()
        self.assertTrue(tasks[0]['completed'])
    
    def test_complete_task_only_affects_target(self):
        """Test that completing one task doesn't affect others."""
        self.manager.complete_task(1)
        tasks = self.manager.get_all_tasks()
        self.assertTrue(tasks[0]['completed'])
        self.assertFalse(tasks[1]['completed'])
    
    def test_complete_nonexistent_task_raises_error(self):
        """Test that completing non-existent task raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.manager.complete_task(999)
        self.assertIn("not found", str(context.exception))
    
    def test_complete_already_completed_task(self):
        """Test completing an already completed task (should stay completed)."""
        self.manager.complete_task(1)
        self.manager.complete_task(1)
        tasks = self.manager.get_all_tasks()
        self.assertTrue(tasks[0]['completed'])


class TestGetAllTasks(unittest.TestCase):
    """Test the get_all_tasks function."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_get_all_tasks_empty_list(self):
        """Test getting all tasks when list is empty."""
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 0)
        self.assertIsInstance(tasks, list)
    
    def test_get_all_tasks_returns_list(self):
        """Test that get_all_tasks returns a list."""
        self.manager.add_task("Task 1")
        tasks = self.manager.get_all_tasks()
        self.assertIsInstance(tasks, list)
    
    def test_get_all_tasks_returns_all_tasks(self):
        """Test that all tasks are returned."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        self.manager.add_task("Task 3")
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 3)
    
    def test_get_all_tasks_includes_completed(self):
        """Test that completed tasks are included."""
        id1 = self.manager.add_task("Task 1")
        id2 = self.manager.add_task("Task 2")
        self.manager.complete_task(id1)
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 2)
    
    def test_get_all_tasks_returns_correct_structure(self):
        """Test that tasks have correct dictionary structure."""
        self.manager.add_task("Test task")
        tasks = self.manager.get_all_tasks()
        task = tasks[0]
        self.assertIn('id', task)
        self.assertIn('title', task)
        self.assertIn('completed', task)


class TestGetPendingTasks(unittest.TestCase):
    """Test the get_pending_tasks function."""
    
    def setUp(self):
        self.manager = TodoListManager()
        self.id1 = self.manager.add_task("Pending task 1")
        self.id2 = self.manager.add_task("Task to complete")
        self.id3 = self.manager.add_task("Pending task 2")
        self.manager.complete_task(self.id2)
    
    def test_get_pending_tasks_returns_list(self):
        """Test that get_pending_tasks returns a list."""
        pending = self.manager.get_pending_tasks()
        self.assertIsInstance(pending, list)
    
    def test_get_pending_tasks_excludes_completed(self):
        """Test that completed tasks are excluded."""
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 2)
        for task in pending:
            self.assertFalse(task['completed'])
    
    def test_get_pending_tasks_empty_when_all_completed(self):
        """Test that empty list is returned when all tasks are completed."""
        self.manager.complete_task(self.id1)
        self.manager.complete_task(self.id3)
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 0)
    
    def test_get_pending_tasks_all_when_none_completed(self):
        """Test that all tasks are returned when none are completed."""
        manager = TodoListManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        pending = manager.get_pending_tasks()
        self.assertEqual(len(pending), 3)
    
    def test_get_pending_tasks_correct_tasks(self):
        """Test that correct pending tasks are returned."""
        pending = self.manager.get_pending_tasks()
        titles = [task['title'] for task in pending]
        self.assertIn("Pending task 1", titles)
        self.assertIn("Pending task 2", titles)
        self.assertNotIn("Task to complete", titles)


class TestSearchTasks(unittest.TestCase):
    """Test the search_tasks function."""
    
    def setUp(self):
        self.manager = TodoListManager()
        self.manager.add_task("Buy groceries")
        self.manager.add_task("Buy new shoes")
        self.manager.add_task("Clean the house")
        self.manager.add_task("Study Python programming")
    
    def test_search_tasks_returns_list(self):
        """Test that search_tasks returns a list."""
        results = self.manager.search_tasks("buy")
        self.assertIsInstance(results, list)
    
    def test_search_tasks_case_insensitive(self):
        """Test that search is case-insensitive."""
        results = self.manager.search_tasks("BUY")
        self.assertEqual(len(results), 2)
    
    def test_search_tasks_finds_matching_tasks(self):
        """Test that search finds matching tasks."""
        results = self.manager.search_tasks("buy")
        self.assertEqual(len(results), 2)
        titles = [task['title'] for task in results]
        self.assertIn("Buy groceries", titles)
        self.assertIn("Buy new shoes", titles)
    
    def test_search_tasks_partial_match(self):
        """Test that partial matches are found."""
        results = self.manager.search_tasks("prog")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['title'], "Study Python programming")
    
    def test_search_tasks_no_matches(self):
        """Test that empty list is returned when no matches found."""
        results = self.manager.search_tasks("xyz")
        self.assertEqual(len(results), 0)
    
    def test_search_tasks_empty_keyword_raises_error(self):
        """Test that empty keyword raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.manager.search_tasks("")
        self.assertIn("cannot be empty", str(context.exception))
    
    def test_search_tasks_whitespace_keyword_raises_error(self):
        """Test that whitespace-only keyword raises ValueError."""
        with self.assertRaises(ValueError):
            self.manager.search_tasks("   ")
    
    def test_search_tasks_trims_keyword(self):
        """Test that keyword whitespace is trimmed."""
        results = self.manager.search_tasks("  buy  ")
        self.assertEqual(len(results), 2)


if __name__ == '__main__':
    unittest.main()
