"""
Integration tests for Todo List Manager.
Tests multiple functions working together in realistic workflows.
"""

import unittest
from todo_list import TodoListManager


class TestAddAndRetrieveWorkflow(unittest.TestCase):
    """Test adding tasks and retrieving them together."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_add_multiple_and_get_all(self):
        """Test adding multiple tasks and retrieving all."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        self.manager.add_task("Task 3")
        
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 3)
        titles = [task['title'] for task in tasks]
        self.assertIn("Task 1", titles)
        self.assertIn("Task 2", titles)
        self.assertIn("Task 3", titles)
    
    def test_add_and_verify_pending(self):
        """Test that newly added tasks appear in pending list."""
        id1 = self.manager.add_task("New task 1")
        id2 = self.manager.add_task("New task 2")
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 2)
        
        for task in pending:
            self.assertFalse(task['completed'])


class TestCompleteWorkflow(unittest.TestCase):
    """Test complete workflow including adding, completing, and filtering."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_complete_some_tasks_workflow(self):
        """Test completing some tasks and checking pending vs all."""
        id1 = self.manager.add_task("Task 1")
        id2 = self.manager.add_task("Task 2")
        id3 = self.manager.add_task("Task 3")
        id4 = self.manager.add_task("Task 4")
        id5 = self.manager.add_task("Task 5")
        
        self.manager.complete_task(id2)
        self.manager.complete_task(id4)
        
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 5)
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 3)
        
        pending_ids = [task['id'] for task in pending]
        self.assertIn(id1, pending_ids)
        self.assertIn(id3, pending_ids)
        self.assertIn(id5, pending_ids)
        self.assertNotIn(id2, pending_ids)
        self.assertNotIn(id4, pending_ids)
    
    def test_complete_all_tasks_workflow(self):
        """Test completing all tasks leaves no pending tasks."""
        ids = []
        for i in range(3):
            task_id = self.manager.add_task(f"Task {i+1}")
            ids.append(task_id)
        
        for task_id in ids:
            self.manager.complete_task(task_id)
        
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 3)
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 0)


class TestRemoveWorkflow(unittest.TestCase):
    """Test removal workflow with other operations."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_add_complete_remove_workflow(self):
        """Test adding, completing, then removing tasks."""
        id1 = self.manager.add_task("Task 1")
        id2 = self.manager.add_task("Task 2")
        id3 = self.manager.add_task("Task 3")
        id4 = self.manager.add_task("Task 4")
        
        self.manager.complete_task(id1)
        self.manager.complete_task(id3)
        
        self.manager.remove_task(id1)
        self.manager.remove_task(id2)
        
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 2)
        
        remaining_ids = [task['id'] for task in all_tasks]
        self.assertIn(id3, remaining_ids)
        self.assertIn(id4, remaining_ids)
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]['id'], id4)
    
    def test_remove_and_add_new_tasks(self):
        """Test removing tasks and adding new ones."""
        id1 = self.manager.add_task("Old task 1")
        id2 = self.manager.add_task("Old task 2")
        self.manager.remove_task(id1)
        
        id3 = self.manager.add_task("New task 1")
        id4 = self.manager.add_task("New task 2")
        
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 3)
        
        self.assertEqual(id3, 3)
        self.assertEqual(id4, 4)


class TestSearchWorkflow(unittest.TestCase):
    """Test search functionality with various scenarios."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_search_after_adding_tasks(self):
        """Test searching after adding various tasks."""
        self.manager.add_task("Buy groceries for dinner")
        self.manager.add_task("Buy birthday gift")
        self.manager.add_task("Clean the kitchen")
        self.manager.add_task("Study for exam")
        
        results = self.manager.search_tasks("buy")
        self.assertEqual(len(results), 2)
        
        results = self.manager.search_tasks("kitchen")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['title'], "Clean the kitchen")
    
    def test_search_includes_completed_tasks(self):
        """Test that search includes both completed and pending tasks."""
        id1 = self.manager.add_task("Complete project report")
        id2 = self.manager.add_task("Complete assignment")
        id3 = self.manager.add_task("Start new project")
        
        self.manager.complete_task(id1)
        
        results = self.manager.search_tasks("project")
        self.assertEqual(len(results), 2)
        
        completed_count = sum(1 for task in results if task['completed'])
        self.assertEqual(completed_count, 1)
    
    def test_search_after_removing_tasks(self):
        """Test search results after removing matching tasks."""
        id1 = self.manager.add_task("Buy milk")
        id2 = self.manager.add_task("Buy bread")
        id3 = self.manager.add_task("Clean room")
        
        self.manager.remove_task(id1)
        
        results = self.manager.search_tasks("buy")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['title'], "Buy bread")


class TestComplexWorkflow(unittest.TestCase):
    """Test complex realistic workflows."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_daily_task_management(self):
        """Test a realistic daily task management workflow."""
        tasks = [
            "Check emails",
            "Meeting with team at 10am",
            "Write project report",
            "Buy lunch ingredients",
            "Call dentist"
        ]
        
        task_ids = []
        for task in tasks:
            task_id = self.manager.add_task(task)
            task_ids.append(task_id)
        
        self.assertEqual(len(self.manager.get_all_tasks()), 5)
        self.assertEqual(len(self.manager.get_pending_tasks()), 5)
        
        self.manager.complete_task(task_ids[0])
        self.manager.complete_task(task_ids[1])
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 3)
        
        self.manager.remove_task(task_ids[4])
        
        self.manager.complete_task(task_ids[3])
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]['title'], "Write project report")
        
        all_tasks = self.manager.get_all_tasks()
        completed_count = sum(1 for task in all_tasks if task['completed'])
        self.assertEqual(completed_count, 3)
        self.assertEqual(len(all_tasks), 4)
    
    def test_categorized_task_workflow(self):
        """Test managing tasks with different categories via search."""
        self.manager.add_task("Work: Finish presentation")
        self.manager.add_task("Work: Review code")
        
        self.manager.add_task("Personal: Buy groceries")
        self.manager.add_task("Personal: Call mom")
        
        self.manager.add_task("Shopping: Buy new shoes")
        self.manager.add_task("Shopping: Get birthday gift")
        
        work_tasks = self.manager.search_tasks("Work")
        self.assertEqual(len(work_tasks), 2)
        
        shopping_tasks = self.manager.search_tasks("Shopping")
        self.assertEqual(len(shopping_tasks), 2)
        
        for task in work_tasks:
            self.manager.complete_task(task['id'])
        
        work_tasks_after = self.manager.search_tasks("Work")
        for task in work_tasks_after:
            self.assertTrue(task['completed'])
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 4)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""
    
    def setUp(self):
        self.manager = TodoListManager()
    
    def test_operations_on_empty_list(self):
        """Test that operations work correctly on empty list."""
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)
        
        pending = self.manager.get_pending_tasks()
        self.assertEqual(len(pending), 0)
        
        results = self.manager.search_tasks("anything")
        self.assertEqual(len(results), 0)
    
    def test_complete_then_search(self):
        """Test that completed tasks show up in search with correct status."""
        id1 = self.manager.add_task("Important meeting")
        self.manager.complete_task(id1)
        
        results = self.manager.search_tasks("meeting")
        self.assertEqual(len(results), 1)
        self.assertTrue(results[0]['completed'])
    
    def test_rapid_add_remove_cycle(self):
        """Test rapidly adding and removing tasks."""
        ids = [self.manager.add_task(f"Task {i}") for i in range(10)]
        
        for i in range(0, 10, 2):
            self.manager.remove_task(ids[i])
        
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 5)
        
        remaining_ids = [task['id'] for task in all_tasks]
        for i in range(1, 10, 2):
            self.assertIn(ids[i], remaining_ids)


if __name__ == '__main__':
    unittest.main()
