from enum import Enum

class TaskStatus(Enum):
    """Статусы задач"""
    TODO = "To Do"
    IN_PROGRESS = "In Progress"
    DONE = "Done"
    
    @classmethod
    def from_string(cls, text: str):
        for status in cls:
            if status.value.lower() == text.lower() or status.name.lower() == text.lower():
                return status
        return cls.TODO
    
    @classmethod
    def get_all(cls):
        return [status.value for status in cls]