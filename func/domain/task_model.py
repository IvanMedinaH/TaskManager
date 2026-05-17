class TaskModel:
        def __init__(self, description, priority):
            self.descripcion = description
            self.prioridad = priority
            self.completada = False

        def __str__(self):
            return f"Task: {self.descripcion} | Priority: {self.prioridad}| Completada: {self.completada}"

