'''
This script is the business logic that contains the tasks class to control
adding and viewing tasks for the task manager program. It works with the data
repository that handles the tasks folder from the stored location.

ADDITIONAL NOTE:
For in-memory testing to work, I decided to modify the TaskService class to
take in a task repository as parameter. This allows the test (see tests.py)
to take in a 'mock' or in-memory created repository to prevent actual inter-
action with the text file.
'''
# Import the task repository to retreive data
from data_access import TaskRepository


# Task Service class
class TaskService:
    # Initialize the class with the task repository
    def __init__(self, task_repository=None):
        # To ensure the real reporitory is used in the production code, the
        # if statement is required.
        if task_repository is None:
            task_repository = TaskRepository()

        self.task_repository = task_repository

    def get_all_tasks(self):
        '''
        This function will get all the tasks from the task repository
        '''
        return self.task_repository.get_tasks()

    def save_task(self, task):
        '''
        This function will save the newly created task to the current tasklist
        and will send an instruction to the task_repository to save the new
        tasklist to the file.
        '''
        tasklist = self.get_all_tasks()
        tasklist.append(task)
        self.task_repository.save_tasks(tasklist)

    def find_task(self, title):
        '''
        This function tests if the title is in the task list to allow the
        update task function to operate correctly.
        '''

        tasklist = self.get_all_tasks()

        for i, task in enumerate(tasklist):
            if task[0] == title:
                return i

        return -1

    def update_task(self, index, description):
        '''
        This function will update the task description for the title that the
        user selected.
        '''

        tasklist = self.get_all_tasks()
        tasklist[index][1] = description
        self.task_repository.save_tasks(tasklist)
