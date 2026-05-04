from typing import List, Optional
from .task import Task
from .task_status import TaskStatus
from .task_priority import TaskPriority
from .task_queue import TaskPriorityQueue
from .undo_stack import UndoStack

class TaskManager:
    """Модель (Model) - управление задачами"""
    
    def __init__(self):
        self._tasks: List[Task] = []
        self._task_queue = TaskPriorityQueue()
        self._undo_stack = UndoStack()
    
    # ========== ОСНОВНЫЕ ОПЕРАЦИИ ==========
    
    def add_task(self, task: Task) -> bool:
        """Добавить задачу"""
        self._undo_stack.push(('delete', task.id, task.to_dict()))
        self._tasks.append(task)
        return True
    
    def delete_task(self, task_id: str) -> bool:
        """Удалить задачу"""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._undo_stack.push(('add', task_id, task.to_dict()))
                self._tasks.pop(i)
                # Также удаляем из очереди, если там есть
                self._task_queue.remove(task_id)
                return True
        return False
    
    def update_task(self, task_id: str, **kwargs) -> bool:
        """Обновить задачу"""
        task = self.get_task(task_id)
        if not task:
            return False
        
        # Сохраняем состояние для отмены
        self._undo_stack.push(('update', task_id, task.to_dict()))
        
        if 'title' in kwargs:
            task.title = kwargs['title']
        if 'description' in kwargs:
            task.description = kwargs['description']
        if 'priority' in kwargs:
            task.priority = TaskPriority.from_string(kwargs['priority'])
        if 'status' in kwargs:
            task.status = TaskStatus.from_string(kwargs['status'])
        
        return True
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """Получить задачу по ID"""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> List[Task]:
        """Получить все задачи"""
        return self._tasks.copy()
    
    def get_tasks_count(self) -> int:
        """Получить количество задач"""
        return len(self._tasks)
    
    # ========== ФИЛЬТРАЦИЯ ==========
    
    def filter_by_status(self, status: TaskStatus) -> List[Task]:
        """Фильтрация по статусу"""
        return [task for task in self._tasks if task.status == status]
    
    def filter_by_priority(self, priority: TaskPriority) -> List[Task]:
        """Фильтрация по приоритету"""
        return [task for task in self._tasks if task.priority == priority]
    
    def filter_by_title(self, keyword: str) -> List[Task]:
        """Фильтрация по названию (поиск)"""
        keyword_lower = keyword.lower()
        return [task for task in self._tasks if keyword_lower in task.title.lower()]
    
    # ========== ОПЕРАЦИИ С ОЧЕРЕДЬЮ ==========
    
    def add_to_queue(self, task_id: str) -> bool:
        """Добавить задачу в очередь выполнения"""
        task = self.get_task(task_id)
        if task:
            self._task_queue.enqueue(task)
            return True
        return False
    
    def process_next_task(self) -> Optional[Task]:
        """Обработать следующую задачу из очереди"""
        if not self._task_queue.is_empty():
            task = self._task_queue.dequeue()
            # Меняем статус на "В процессе"
            if task:
                task.status = TaskStatus.IN_PROGRESS
            return task
        return None
    
    def get_queue_tasks(self) -> List[Task]:
        """Получить все задачи в очереди"""
        return self._task_queue.get_all()
    
    def get_queue_size(self) -> int:
        return self._task_queue.size()
    
    # ========== ОТМЕНА ДЕЙСТВИЙ ==========
    
    def undo(self) -> bool:
        """Отменить последнее действие"""
        action = self._undo_stack.pop()
        if not action:
            return False
        
        action_type, task_id, task_data = action
        
        if action_type == 'add':
            # Восстановить удалённую задачу
            task = Task.from_dict(task_data)
            self._tasks.append(task)
        elif action_type == 'delete':
            # Удалить добавленную задачу
            for i, task in enumerate(self._tasks):
                if task.id == task_id:
                    self._tasks.pop(i)
                    break
        elif action_type == 'update':
            # Восстановить старые данные
            task = self.get_task(task_id)
            if task:
                old_task = Task.from_dict(task_data)
                task.title = old_task.title
                task.description = old_task.description
                task.priority = old_task.priority
                task.status = old_task.status
        
        return True
    
    def can_undo(self) -> bool:
        return not self._undo_stack.is_empty()
    
    # ========== СТАТИСТИКА ==========
    
    def get_statistics(self) -> dict:
        """Получить статистику"""
        stats = {
            'total': len(self._tasks),
            'todo': 0,
            'in_progress': 0,
            'done': 0,
            'high_priority': 0,
            'medium_priority': 0,
            'low_priority': 0
        }
        
        for task in self._tasks:
            if task.status == TaskStatus.TODO:
                stats['todo'] += 1
            elif task.status == TaskStatus.IN_PROGRESS:
                stats['in_progress'] += 1
            elif task.status == TaskStatus.DONE:
                stats['done'] += 1
            
            if task.priority == TaskPriority.HIGH:
                stats['high_priority'] += 1
            elif task.priority == TaskPriority.MEDIUM:
                stats['medium_priority'] += 1
            elif task.priority == TaskPriority.LOW:
                stats['low_priority'] += 1
        
        return stats