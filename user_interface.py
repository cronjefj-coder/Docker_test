'''
This will be the user inteface module for the task manager program. Options
are provided to the user to view all tasks or add an additional task.
the tabulate module will also be imported in this function to allow display
of all the tasks to be easily readible for the user.
'''

# Importing required modules
from tabulate import tabulate
from business_logic import TaskService


def start_app():
    '''
    This will represent the user interface of the task manager application
    and run the required operations for the application using the task service
    from the business logic.
    '''
    task_service = TaskService()
    print("Welcome to Task Manager application:")
    while True:
        menu = input('''\nPlease choose one of the following options:
1. View all tasks.
2. Add task.
3. Update task.
4. Exit
: ''')
        # Display all tasks
        if menu == '1':
            tasks = task_service.get_all_tasks()
            headers = ['Title', 'Task Description']
            print(tabulate(tasks, headers=headers, tablefmt='fancy_grid'))

        # Add a task
        elif menu == '2':
            title = input("\nPlease provide a task title: ")
            description = input("Please provide a task description: ")
            new_task = [title, description]
            task_service.save_task(new_task)
            print("Task saved successfully")

        # Update a task
        elif menu == '3':
            tasks = task_service.get_all_tasks()
            headers = ['Title', 'Description']
            print(tabulate(tasks, headers=headers, tablefmt='fancy_grid'))

            while True:
                title = input("\nPlease provide task title to update: ")
                index = task_service.find_task(title)

                if index != -1:
                    break
                else:
                    print("Incorrect title. Please try again")

            new_desc = input("Please provide a new description: ")
            task_service.update_task(index, new_desc)
            print("Task updated successfully.")

        # Exit the program
        elif menu == '4':
            print("Goodbye!")
            raise SystemExit(0)

        # Catching a wrong input from the menu
        else:
            print("Incorrect choice. Please try again.")
