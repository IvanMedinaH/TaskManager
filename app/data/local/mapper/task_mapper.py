from app.domain.model.task_model import TaskModel


class TaskMapper:

    @staticmethod
    def from_line(line: str) -> TaskModel:

        line = line.strip()

        parts = line.split("|")

        description = parts[0].replace("Task:", "").strip()

        priority = parts[1].replace("Priority:", "").strip()

        completed = (
                parts[2]
                .replace("Completada:", "")
                .strip()
                .lower() == "true"
        )

        task = TaskModel(
            description=description,
            priority=priority
        )

        task.completed = completed

        return task
