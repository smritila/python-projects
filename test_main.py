import unittest
from main import add_task, view_tasks, tasks

class TestTodoList(unittest.TestCase):
    def setUp(self):
        # Reset the tasks list before each test
        global tasks
        tasks.clear()

    def test_add_valid_task(self):
        result = add_task("Buy milk")
        self.assertEqual(result, "Task added successfully!")
        self.assertIn("Buy milk", tasks)

    def test_add_empty_task(self):
        result = add_task("")
        self.assertEqual(result, "Task cannot be empty. Please enter a valid task.")
        self.assertEqual(len(tasks), 0)

    def test_view_tasks_empty(self):
        result = view_tasks()
        self.assertEqual(result, "No tasks in the list.")

    def test_view_tasks_with_items(self):
        add_task("Task 1")
        add_task("Task 2")
        result = view_tasks()
        expected = "\n--- Your Tasks ---\n1.  Task 1\n2.  Task 2"
        self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()