"""
Console-based Todo Application
A simple task management system with full CRUD operations
"""

class Task:
    """Represents a single task with ID, description, and completion status"""
    
    def __init__(self, task_id, description):
        self.id = task_id
        self.description = description
        self.completed = False
    
    def mark_complete(self):
        """Mark the task as completed"""
        self.completed = True
    
    def update_description(self, new_description):
        """Update the task description"""
        self.description = new_description
    
    def __str__(self):
        status = "✓" if self.completed else " "
        return f"[{status}] {self.id}. {self.description}"


class TodoApp:
    """Main Todo application managing a collection of tasks"""
    
    def __init__(self):
        self.tasks = []
        self.next_id = 1
    
    def add_task(self, description):
        """Add a new task to the list"""
        if not description.strip():
            print("❌ Task description cannot be empty!")
            return
        
        task = Task(self.next_id, description)
        self.tasks.append(task)
        print(f"✅ Task added successfully with ID {self.next_id}")
        self.next_id += 1
    
    def delete_task(self, task_id):
        """Delete a task by ID"""
        task = self._find_task(task_id)
        if task:
            self.tasks.remove(task)
            print(f"✅ Task {task_id} deleted successfully")
        else:
            print(f"❌ Task with ID {task_id} not found")
    
    def update_task(self, task_id, new_description):
        """Update a task's description"""
        if not new_description.strip():
            print("❌ Task description cannot be empty!")
            return
        
        task = self._find_task(task_id)
        if task:
            task.update_description(new_description)
            print(f"✅ Task {task_id} updated successfully")
        else:
            print(f"❌ Task with ID {task_id} not found")
    
    def mark_task_complete(self, task_id):
        """Mark a task as complete"""
        task = self._find_task(task_id)
        if task:
            if task.completed:
                print(f"ℹ️  Task {task_id} is already completed")
            else:
                task.mark_complete()
                print(f"✅ Task {task_id} marked as complete")
        else:
            print(f"❌ Task with ID {task_id} not found")
    
    def view_all_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            print("\nNo tasks found. Add some tasks to get started!")
            return
        
        print("\n" + "="*50)
        print("YOUR TASKS")
        print("="*50)
        for task in self.tasks:
            print(task)
        print("="*50)
    
    def _find_task(self, task_id):
        """Helper method to find a task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*50)
        print("Welcome to Console Todo App!")
        print("="*50)
        
        while True:
            self._display_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == "1":
                description = input("Enter task description: ").strip()
                self.add_task(description)
            
            elif choice == "2":
                self.view_all_tasks()
            
            elif choice == "3":
                try:
                    task_id = int(input("Enter task ID to update: "))
                    new_description = input("Enter new description: ").strip()
                    self.update_task(task_id, new_description)
                except ValueError:
                    print("❌ Please enter a valid task ID (number)")
            
            elif choice == "4":
                try:
                    task_id = int(input("Enter task ID to mark complete: "))
                    self.mark_task_complete(task_id)
                except ValueError:
                    print("❌ Please enter a valid task ID (number)")
            
            elif choice == "5":
                try:
                    task_id = int(input("Enter task ID to delete: "))
                    self.delete_task(task_id)
                except ValueError:
                    print("❌ Please enter a valid task ID (number)")
            
            elif choice == "6":
                print("\n👋 Thank you for using Todo App! Goodbye!")
                break
            
            else:
                print("❌ Invalid choice. Please select 1-6")
            
            input("\nPress Enter to continue...")
    
    def _display_menu(self):
        """Display the main menu"""
        print("\n" + "-"*50)
        print("MENU")
        print("-"*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Mark Task Complete")
        print("5. Delete Task")
        print("6. Exit")
        print("-"*50)


def main():
    """Entry point for the application"""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()