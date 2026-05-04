from typing import List, Optional
from models.task import Task
from models.task_status import TaskStatus
from models.task_priority import TaskPriority

class ConsoleView:
    """Представление (View) - консольный интерфейс"""
    
    @staticmethod
    def clear_screen():
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_header(title: str):
        print("\n" + "=" * 55)
        print(f"        {title}")
        print("=" * 55)
    
    @staticmethod
    def print_menu():
        print("\n" + "=" * 55)
        print("        📋 TASK MANAGER SYSTEM")
        print("=" * 55)
        print("1. ➕ Создать задачу")
        print("2. 📋 Список всех задач")
        print("3. ✏️ Редактировать задачу")
        print("4. 🗑️ Удалить задачу")
        print("5. 🔍 Фильтрация задач")
        print("6. 📊 Статистика")
        print("7. 📝 Управление очередью задач")
        print("8. ↩️ Отменить последнее действие")
        print("9. 💾 Сохранить и выйти")
        print("=" * 55)
    
    @staticmethod
    def display_tasks(tasks: List[Task], title: str = "Задачи"):
        if not tasks:
            print(f"\n📭 {title} не найдены.")
            return
        
        print("\n" + "=" * 70)
        print(f"  {title} ({len(tasks)})")
        print("=" * 70)
        
        for i, task in enumerate(tasks, 1):
            status_icon = {
                TaskStatus.TODO: "⏳",
                TaskStatus.IN_PROGRESS: "🔄",
                TaskStatus.DONE: "✅"
            }.get(task.status, "❓")
            
            priority_icon = {
                TaskPriority.HIGH: "🔴",
                TaskPriority.MEDIUM: "🟡",
                TaskPriority.LOW: "🟢"
            }.get(task.priority, "⚪")
            
            print(f"{i:2}. [{task.id}] {priority_icon} {task.title[:30]:30} "
                  f"{status_icon} {task.status.value:12} "
                  f"Приоритет: {task.priority.display_name}")
            
            if task.description:
                print(f"     📝 {task.description[:50]}")
        
        print("=" * 70)
    
    @staticmethod
    def display_task_detail(task: Task):
        if not task:
            print("❌ Задача не найдена!")
            return
        
        print("\n" + "=" * 50)
        print("  ПОДРОБНАЯ ИНФОРМАЦИЯ О ЗАДАЧЕ")
        print("=" * 50)
        print(f"ID:          {task.id}")
        print(f"Название:    {task.title}")
        print(f"Описание:    {task.description}")
        print(f"Статус:      {task.status.value}")
        print(f"Приоритет:   {task.priority.display_name}")
        print(f"Создана:     {task.created_at.strftime('%Y-%m-%d %H:%M')}")
        print(f"Обновлена:   {task.updated_at.strftime('%Y-%m-%d %H:%M')}")
        print("=" * 50)
    
    @staticmethod
    def display_statistics(stats: dict):
        print("\n" + "=" * 50)
        print("        📊 СТАТИСТИКА ЗАДАЧ")
        print("=" * 50)
        print(f"📌 Всего задач:        {stats['total']}")
        print(f"⏳ To Do:              {stats['todo']}")
        print(f"🔄 In Progress:       {stats['in_progress']}")
        print(f"✅ Done:               {stats['done']}")
        print("-" * 50)
        print(f"🔴 High Priority:      {stats['high_priority']}")
        print(f"🟡 Medium Priority:    {stats['medium_priority']}")
        print(f"🟢 Low Priority:       {stats['low_priority']}")
        print("=" * 50)
    
    @staticmethod
    def display_queue_tasks(tasks: List[Task]):
        if not tasks:
            print("\n📭 Очередь задач пуста.")
            return
        
        print("\n" + "=" * 55)
        print("        📝 ОЧЕРЕДЬ ЗАДАЧ (по приоритету)")
        print("=" * 55)
        
        for i, task in enumerate(tasks, 1):
            priority_icon = {
                TaskPriority.HIGH: "🔴 [HIGH]",
                TaskPriority.MEDIUM: "🟡 [MEDIUM]",
                TaskPriority.LOW: "🟢 [LOW]"
            }.get(task.priority, "⚪")
            
            print(f"{i}. {priority_icon} {task.title}")
        
        print("=" * 55)
    
    @staticmethod
    def get_input(prompt: str, allow_empty: bool = False) -> str:
        while True:
            value = input(prompt).strip()
            if value or allow_empty:
                return value
            ConsoleView.display_error("Поле не может быть пустым!")
    
    @staticmethod
    def get_choice(prompt: str, options: List[str]) -> str:
        while True:
            value = input(prompt).strip()
            if value.lower() in [opt.lower() for opt in options]:
                return value.lower()
            print(f"❌ Введите одно из: {', '.join(options)}")
    
    @staticmethod
    def get_number(prompt: str, min_val: float = None, max_val: float = None) -> Optional[float]:
        while True:
            try:
                value = float(input(prompt).strip())
                if min_val is not None and value < min_val:
                    print(f"❌ Значение должно быть не меньше {min_val}")
                    continue
                if max_val is not None and value > max_val:
                    print(f"❌ Значение должно быть не больше {max_val}")
                    continue
                return value
            except ValueError:
                print("❌ Введите число!")
    
    @staticmethod
    def display_message(message: str, is_error: bool = False):
        prefix = "❌" if is_error else "✅"
        print(f"\n{prefix} {message}")
    
    @staticmethod
    def display_error(message: str):
        print(f"\n❌ {message}")
    
    @staticmethod
    def wait_for_enter():
        input("\nНажмите Enter для продолжения...")