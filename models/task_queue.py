from collections import deque
from typing import List, Optional
from .task import Task
from .task_priority import TaskPriority

class TaskPriorityQueue:
    """Очередь задач по приоритету (FIFO с учётом приоритета)"""
    
    def __init__(self):
        self._high_queue = deque()
        self._medium_queue = deque()
        self._low_queue = deque()
    
    def enqueue(self, task: Task):
        """Добавить задачу в очередь в соответствии с приоритетом"""
        if task.priority == TaskPriority.HIGH:
            self._high_queue.append(task)
        elif task.priority == TaskPriority.MEDIUM:
            self._medium_queue.append(task)
        else:
            self._low_queue.append(task)
    
    def dequeue(self) -> Optional[Task]:
        """Извлечь задачу с наивысшим приоритетом (FIFO внутри приоритета)"""
        if self._high_queue:
            return self._high_queue.popleft()
        elif self._medium_queue:
            return self._medium_queue.popleft()
        elif self._low_queue:
            return self._low_queue.popleft()
        return None
    
    def peek(self) -> Optional[Task]:
        """Посмотреть следующую задачу без извлечения"""
        if self._high_queue:
            return self._high_queue[0]
        elif self._medium_queue:
            return self._medium_queue[0]
        elif self._low_queue:
            return self._low_queue[0]
        return None
    
    def is_empty(self) -> bool:
        return not any([self._high_queue, self._medium_queue, self._low_queue])
    
    def size(self) -> int:
        return len(self._high_queue) + len(self._medium_queue) + len(self._low_queue)
    
    def get_all(self) -> List[Task]:
        """Получить все задачи в очереди (по приоритету)"""
        result = list(self._high_queue)
        result.extend(self._medium_queue)
        result.extend(self._low_queue)
        return result
    
    def remove(self, task_id: str) -> bool:
        """Удалить задачу из очереди по ID"""
        for queue in [self._high_queue, self._medium_queue, self._low_queue]:
            for i, task in enumerate(queue):
                if task.id == task_id:
                    del queue[i]
                    return True
        return False
    
    def clear(self):
        """Очистить очередь"""
        self._high_queue.clear()
        self._medium_queue.clear()
        self._low_queue.clear()