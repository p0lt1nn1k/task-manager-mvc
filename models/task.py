import uuid
from datetime import datetime
from typing import Optional
from .task_status import TaskStatus
from .task_priority import TaskPriority

class Task:
    """Класс задачи (Model)"""
    
    def __init__(self, title: str, description: str, priority: TaskPriority, 
                 status: TaskStatus = TaskStatus.TODO):
        self._id = str(uuid.uuid4())[:8]
        self._title = title
        self._description = description
        self._priority = priority
        self._status = status
        self._created_at = datetime.now()
        self._updated_at = datetime.now()
    
    # Геттеры и сеттеры (инкапсуляция)
    @property
    def id(self) -> str:
        return self._id
    
    @property
    def title(self) -> str:
        return self._title
    
    @title.setter
    def title(self, value: str):
        if value and value.strip():
            self._title = value.strip()
            self._updated_at = datetime.now()
    
    @property
    def description(self) -> str:
        return self._description
    
    @description.setter
    def description(self, value: str):
        self._description = value.strip() if value else ""
        self._updated_at = datetime.now()
    
    @property
    def priority(self) -> TaskPriority:
        return self._priority
    
    @priority.setter
    def priority(self, value: TaskPriority):
        self._priority = value
        self._updated_at = datetime.now()
    
    @property
    def status(self) -> TaskStatus:
        return self._status
    
    @status.setter
    def status(self, value: TaskStatus):
        self._status = value
        self._updated_at = datetime.now()
    
    @property
    def created_at(self) -> datetime:
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        return self._updated_at
    
    def to_dict(self) -> dict:
        """Преобразовать в словарь для JSON"""
        return {
            'id': self._id,
            'title': self._title,
            'description': self._description,
            'priority': self._priority.display_name,
            'priority_level': self._priority.level,
            'status': self._status.value,
            'created_at': self._created_at.isoformat(),
            'updated_at': self._updated_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Создать задачу из словаря"""
        priority = TaskPriority.from_string(data['priority'])
        status = TaskStatus.from_string(data['status'])
        
        task = cls(
            title=data['title'],
            description=data['description'],
            priority=priority,
            status=status
        )
        task._id = data['id']
        task._created_at = datetime.fromisoformat(data['created_at'])
        task._updated_at = datetime.fromisoformat(data['updated_at'])
        return task
    
    def __str__(self):
        priority_icon = {
            TaskPriority.HIGH: "🔴",
            TaskPriority.MEDIUM: "🟡",
            TaskPriority.LOW: "🟢"
        }.get(self._priority, "⚪")
        
        return f"[{self._id}] {priority_icon} {self._title} ({self._status.value})"
    
    def __lt__(self, other):
        """Для сортировки по приоритету (высший приоритет - первым)"""
        return self._priority.level > other._priority.level
