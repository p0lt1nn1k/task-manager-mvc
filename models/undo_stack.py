from typing import List, Optional, Tuple, Any

class UndoStack:
    """Стек для отмены последних действий (LIFO)"""
    
    def __init__(self, max_size: int = 50):
        self._stack = []
        self._max_size = max_size
    
    def push(self, action: Tuple[str, Any]):
        """Добавить действие в стек"""
        self._stack.append(action)
        # Ограничиваем размер стека
        if len(self._stack) > self._max_size:
            self._stack.pop(0)
    
    def pop(self) -> Optional[Tuple[str, Any]]:
        """Извлечь последнее действие"""
        if not self.is_empty():
            return self._stack.pop()
        return None
    
    def peek(self) -> Optional[Tuple[str, Any]]:
        """Посмотреть последнее действие без извлечения"""
        if not self.is_empty():
            return self._stack[-1]
        return None
    
    def is_empty(self) -> bool:
        return len(self._stack) == 0
    
    def clear(self):
        self._stack.clear()
    
    def size(self) -> int:
        return len(self._stack)