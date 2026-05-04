import unittest
import os
import tempfile
from models.task import Task
from models.task_status import TaskStatus
from models.task_priority import TaskPriority
from models.task_manager import TaskManager
from models.storage import Storage

class TestTaskManager(unittest.TestCase):
    """Тесты для Task Manager"""
    
    def setUp(self):
        self.manager = TaskManager()
        self.test_task = Task(
            title="Тестовая задача",
            description="Описание теста",
            priority=TaskPriority.HIGH
        )
    
    # ========== ПОЗИТИВНЫЕ ТЕСТЫ ==========
    
    def test_add_task_positive(self):
        """Позитивный тест: добавление задачи"""
        self.manager.add_task(self.test_task)
        self.assertEqual(self.manager.get_tasks_count(), 1)
        self.assertEqual(self.manager.get_task(self.test_task.id).title, "Тестовая задача")
    
    def test_delete_task_positive(self):
        """Позитивный тест: удаление задачи"""
        self.manager.add_task(self.test_task)
        result = self.manager.delete_task(self.test_task.id)
        self.assertTrue(result)
        self.assertEqual(self.manager.get_tasks_count(), 0)
    
    def test_update_task_positive(self):
        """Позитивный тест: обновление задачи"""
        self.manager.add_task(self.test_task)
        result = self.manager.update_task(self.test_task.id, title="Новое название")
        self.assertTrue(result)
        self.assertEqual(self.manager.get_task(self.test_task.id).title, "Новое название")
    
    def test_filter_by_status_positive(self):
        """Позитивный тест: фильтрация по статусу"""
        self.manager.add_task(self.test_task)
        filtered = self.manager.filter_by_status(TaskStatus.TODO)
        self.assertEqual(len(filtered), 1)
    
    def test_filter_by_priority_positive(self):
        """Позитивный тест: фильтрация по приоритету"""
        self.manager.add_task(self.test_task)
        filtered = self.manager.filter_by_priority(TaskPriority.HIGH)
        self.assertEqual(len(filtered), 1)
    
    def test_queue_positive(self):
        """Позитивный тест: очередь задач"""
        self.manager.add_task(self.test_task)
        self.manager.add_to_queue(self.test_task.id)
        self.assertEqual(self.manager.get_queue_size(), 1)
        
        processed = self.manager.process_next_task()
        self.assertEqual(processed.id, self.test_task.id)
        self.assertEqual(processed.status, TaskStatus.IN_PROGRESS)
    
    def test_undo_positive(self):
        """Позитивный тест: отмена действия"""
        self.manager.add_task(self.test_task)
        self.manager.delete_task(self.test_task.id)
        self.assertEqual(self.manager.get_tasks_count(), 0)
        
        self.manager.undo()
        self.assertEqual(self.manager.get_tasks_count(), 1)
    
    # ========== НЕГАТИВНЫЕ ТЕСТЫ ==========
    
    def test_delete_nonexistent_task_negative(self):
        """Негативный тест: удаление несуществующей задачи"""
        result = self.manager.delete_task("nonexistent")
        self.assertFalse(result)
    
    def test_update_nonexistent_task_negative(self):
        """Негативный тест: обновление несуществующей задачи"""
        result = self.manager.update_task("nonexistent", title="test")
        self.assertFalse(result)
    
    def test_add_to_queue_nonexistent_negative(self):
        """Негативный тест: добавление в очередь несуществующей задачи"""
        result = self.manager.add_to_queue("nonexistent")
        self.assertFalse(result)
    
    def test_undo_empty_negative(self):
        """Негативный тест: отмена из пустого стека"""
        result = self.manager.undo()
        self.assertFalse(result)
    
    # ========== ГРАНИЧНЫЕ ТЕСТЫ ==========
    
    def test_empty_filter_boundary(self):
        """Граничный тест: фильтрация пустого списка"""
        filtered = self.manager.filter_by_status(TaskStatus.TODO)
        self.assertEqual(len(filtered), 0)
    
    def test_empty_queue_boundary(self):
        """Граничный тест: обработка пустой очереди"""
        result = self.manager.process_next_task()
        self.assertIsNone(result)
    
    def test_task_with_empty_description_boundary(self):
        """Граничный тест: задача с пустым описанием"""
        task = Task("Задача", "", TaskPriority.MEDIUM)
        self.assertEqual(task.description, "")
    
    def test_json_storage_boundary(self):
        """Граничный тест: сохранение/загрузка JSON"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as tmp:
            tmp_path = tmp.name
        
        storage = Storage(tmp_path)
        self.manager.add_task(self.test_task)
        
        result = storage.save(self.manager)
        self.assertTrue(result)
        
        new_manager = TaskManager()
        storage.load(new_manager)
        self.assertEqual(new_manager.get_tasks_count(), 1)
        
        os.unlink(tmp_path)


if __name__ == '__main__':
    unittest.main()