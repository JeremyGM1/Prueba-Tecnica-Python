from app.domain.task import Task

class TaskUseCases:
    def __init__(self, repository):
        self.repo = repository

    def create_task(self, data: dict) -> Task:
        return self.repo.add(data)

    def get_task(self, task_id: int) -> Task:
        return self.repo.get(task_id)

    def list_tasks(self) -> list[Task]:
        return self.repo.list()

    def update_task(self, task_id: int, data: dict) -> Task:
        return self.repo.update(task_id, data)

    def delete_task(self, task_id: int) -> bool:
        return self.repo.delete(task_id)