'''
For the testing module I did some more research on tests from
https://docs.python.org/3/library/unittest.html to test different functions
of the program.

ADDITIONAL NOTE: After evaluation I was requested to run the test in-memory.
I added additional 'mock' class and modified the business_logic.py file to
accommodate in-memory testing.
'''
# Import the different modules
import unittest
from business_logic import TaskService


class MockRepository:
    '''
    This is a mock repository for use in the tests to prevent the test
    from intervering with the production code files. This will run in-
    memory tests.
    '''

    def __init__(self):
        self.tasks = [['Task 1', 'First task'], ['Task 2', 'Second Task']]

    def get_tasks(self):
        return self.tasks

    def save_tasks(self, tasklist):
        self.tasks = tasklist


class TestTaskService(unittest.TestCase):
    '''
    As per the updated business logic, the mock repository will be used to
    accommodate the test.
    '''

    def setUp(self):
        self.repository = MockRepository()
        self.task_service = TaskService(self.repository)

    # Case 1: Test get all tasks
    def test_get_all_tasks(self):
        tasklist = self.task_service.get_all_tasks()

        self.assertTrue(tasklist)

    # Case 2: Test save tasks
    def test_save_task(self):
        initial_count = len(self.task_service.get_all_tasks())
        new_task = ['title', 'description']

        self.task_service.save_task(new_task)

        new_count = len(self.task_service.get_all_tasks())

        self.assertEqual(new_count, initial_count + 1)
        self.assertIn(new_task, self.task_service.get_all_tasks())

    # Case 3: Test find tasks
    def test_find_task(self):
        title1 = 'Task 1'
        title2 = 'Task 4'

        index1 = self.task_service.find_task(title1)
        index2 = self.task_service.find_task(title2)

        self.assertEqual(index1, 0)
        self.assertEqual(index2, -1)

    # Case 4: test update task:
    def test_update_task(self):
        index = 0
        desc = 'Test successfull'
        self.task_service.update_task(index, desc)
        tasklist = self.task_service.get_all_tasks()
        new_desc = tasklist[index][1]

        self.assertEqual(desc, new_desc)


if __name__ == '__main__':
    unittest.main()
