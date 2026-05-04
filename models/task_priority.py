from enum import Enum

class TaskPriority(Enum):
    """Приоритеты задач"""
    LOW = (1, "Low")
    MEDIUM = (2, "Medium")
    HIGH = (3, "High")
    
    def __init__(self, level: int, display_name: str):
        self.level = level
        self.display_name = display_name
    
    @classmethod
    def from_string(cls, text: str):
        for priority in cls:
            if priority.display_name.lower() == text.lower() or priority.name.lower() == text.lower():
                return priority
        return cls.MEDIUM
    
    @classmethod
    def get_all(cls):
        return [priority.display_name for priority in cls]