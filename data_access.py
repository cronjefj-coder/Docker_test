'''
This is the task repository that will handle retreiving tasks from the file
and saving tasks to the file.
'''


class TaskRepository:
    def get_tasks(self):
        '''
        This function creates a tasklist from the tasks.txt file. If the file
        does not exist, it will send an error to the user and exit.

        RETURNS:
        Returns a tasklist with the tasks in the tasks.txt file.
        '''
        # Create and empty task list
        tasklist = []

        try:
            with open('tasks.txt', 'r') as file:
                for lines in file:
                    temp = lines.strip().split(', ')
                    tasklist.append(temp)

        except FileNotFoundError:
            print("File not found.")
            raise SystemExit(0)

        return tasklist

    def save_tasks(self, tasklist):
        '''
        This function will save the updated tasklist to the file.
        '''
        try:
            with open('tasks.txt', 'w') as file:
                for task in tasklist:
                    file.write(f'{task[0]}, {task[1]}\n')

        except FileNotFoundError:
            print("File not found.")
