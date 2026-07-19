class TaskModel:
        def __init__(self, description, priority):
            self.description = description
            self.priority = priority
            self.completed = False

        def __str__(self):
            return f"Task: {self.description} | Priority: {self.priority}| Completada: {self.completed}"

