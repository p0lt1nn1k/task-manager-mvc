import json
import os
from typing import List
from .task import Task
from .task_manager import TaskManager

class Storage:
    """Сохранение и загрузка данных в JSON"""
    
    def __init__(self, filename: str = "data/tasks.json"):
        self.filename = filename
        self._ensure_directory()
    
    def _ensure_directory(self):
        directory = os.path.dirname(self.filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
    
    def save(self, manager: TaskManager) -> bool:
        """Сохранить все задачи в JSON"""
        try:
            tasks_data = [task.to_dict() for task in manager.get_all_tasks()]
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(tasks_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"❌ Ошибка сохранения: {e}")
            return False
    
    def load(self, manager: TaskManager) -> bool:
        """Загрузить задачи из JSON"""
        if not os.path.exists(self.filename):
            return True
        
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                tasks_data = json.load(f)
                for task_data in tasks_data:
                    task = Task.from_dict(task_data)
                    manager.add_task(task)
            return True
        except Exception as e:
            print(f"❌ Ошибка загрузки: {e}")
            return False