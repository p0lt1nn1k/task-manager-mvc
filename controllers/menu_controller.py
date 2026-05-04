from models.task import Task
from models.task_manager import TaskManager
from models.task_status import TaskStatus
from models.task_priority import TaskPriority
from models.storage import Storage
from views.console_view import ConsoleView

class MenuController:
    """Контроллер (Controller) - обработка команд пользователя"""
    
    def __init__(self):
        self.manager = TaskManager()
        self.storage = Storage()
        self.view = ConsoleView()
        self.running = True
    
    def run(self):
        """Запуск приложения"""
        self.view.clear_screen()
        self.view.display_message("Добро пожаловать в Task Manager!", False)
        
        # Загружаем сохранённые задачи
        self.storage.load(self.manager)
        
        while self.running:
            self.view.print_menu()
            choice = self.view.get_input("\nВыберите действие (1-9): ")
            
            if choice == '1':
                self._create_task()
            elif choice == '2':
                self._show_all_tasks()
            elif choice == '3':
                self._edit_task()
            elif choice == '4':
                self._delete_task()
            elif choice == '5':
                self._filter_tasks()
            elif choice == '6':
                self._show_statistics()
            elif choice == '7':
                self._queue_menu()
            elif choice == '8':
                self._undo_action()
            elif choice == '9':
                self._exit_app()
            else:
                self.view.display_error("Неверный выбор!")
            
            self.view.wait_for_enter()
    
    def _create_task(self):
        """Создать новую задачу"""
        self.view.print_header("СОЗДАНИЕ НОВОЙ ЗАДАЧИ")
        
        title = self.view.get_input("Название задачи: ")
        description = self.view.get_input("Описание: ", allow_empty=True)
        
        print(f"\nДоступные приоритеты: {TaskPriority.get_all()}")
        priority_str = self.view.get_choice("Выберите приоритет (Low/Medium/High): ", 
                                             [p.lower() for p in TaskPriority.get_all()])
        priority = TaskPriority.from_string(priority_str)
        
        task = Task(title, description, priority)
        self.manager.add_task(task)
        self.view.display_message(f"Задача '{title}' создана! ID: {task.id}")
    
    def _show_all_tasks(self):
        """Показать все задачи"""
        tasks = self.manager.get_all_tasks()
        if tasks:
            self.view.display_tasks(tasks, "ВСЕ ЗАДАЧИ")
        else:
            self.view.display_message("Нет задач для отображения!", True)
    
    def _edit_task(self):
        """Редактировать задачу"""
        tasks = self.manager.get_all_tasks()
        if not tasks:
            self.view.display_message("Нет задач для редактирования!", True)
            return
        
        self.view.display_tasks(tasks, "ВЫБЕРИТЕ ЗАДАЧУ ДЛЯ РЕДАКТИРОВАНИЯ")
        task_id = self.view.get_input("Введите ID задачи: ")
        
        task = self.manager.get_task(task_id)
        if not task:
            self.view.display_error("Задача не найдена!")
            return
        
        self.view.display_task_detail(task)
        
        print("\n--- РЕДАКТИРОВАНИЕ ---")
        print(f"1. Название (сейчас: {task.title})")
        print(f"2. Описание (сейчас: {task.description[:30]}...)")
        print(f"3. Статус (сейчас: {task.status.value})")
        print(f"4. Приоритет (сейчас: {task.priority.display_name})")
        print("0. Отмена")
        
        field = self.view.get_input("Выберите поле для редактирования (0-4): ")
        
        if field == '1':
            new_title = self.view.get_input("Новое название: ")
            self.manager.update_task(task_id, title=new_title)
            self.view.display_message("Название обновлено!")
        
        elif field == '2':
            new_desc = self.view.get_input("Новое описание: ", allow_empty=True)
            self.manager.update_task(task_id, description=new_desc)
            self.view.display_message("Описание обновлено!")
        
        elif field == '3':
            print(f"Доступные статусы: {[s.value for s in TaskStatus]}")
            status_str = self.view.get_choice("Новый статус: ", 
                                               [s.value.lower() for s in TaskStatus])
            self.manager.update_task(task_id, status=status_str)
            self.view.display_message("Статус обновлён!")
        
        elif field == '4':
            print(f"Доступные приоритеты: {TaskPriority.get_all()}")
            priority_str = self.view.get_choice("Новый приоритет: ", 
                                                 [p.lower() for p in TaskPriority.get_all()])
            self.manager.update_task(task_id, priority=priority_str)
            self.view.display_message("Приоритет обновлён!")
        
        elif field == '0':
            self.view.display_message("Редактирование отменено")
    
    def _delete_task(self):
        """Удалить задачу"""
        tasks = self.manager.get_all_tasks()
        if not tasks:
            self.view.display_message("Нет задач для удаления!", True)
            return
        
        self.view.display_tasks(tasks, "ВЫБЕРИТЕ ЗАДАЧУ ДЛЯ УДАЛЕНИЯ")
        task_id = self.view.get_input("Введите ID задачи для удаления: ")
        
        task = self.manager.get_task(task_id)
        if task:
            confirm = self.view.get_choice(f"Удалить задачу '{task.title}'? (y/n): ", ['y', 'n'])
            if confirm == 'y':
                if self.manager.delete_task(task_id):
                    self.view.display_message(f"Задача '{task.title}' удалена!")
                else:
                    self.view.display_error("Ошибка при удалении!")
        else:
            self.view.display_error("Задача не найдена!")
    
    def _filter_tasks(self):
        """Фильтрация задач"""
        self.view.print_header("ФИЛЬТРАЦИЯ ЗАДАЧ")
        print("1. По статусу")
        print("2. По приоритету")
        print("3. По названию (поиск)")
        print("0. Назад")
        
        choice = self.view.get_input("Выберите (0-3): ")
        
        if choice == '1':
            status_str = self.view.get_choice("Статус (To Do/In Progress/Done): ", 
                                               [s.value.lower() for s in TaskStatus])
            status = TaskStatus.from_string(status_str)
            filtered = self.manager.filter_by_status(status)
            self.view.display_tasks(filtered, f"ЗАДАЧИ СО СТАТУСОМ: {status.value}")
        
        elif choice == '2':
            priority_str = self.view.get_choice("Приоритет (Low/Medium/High): ", 
                                                 [p.lower() for p in TaskPriority.get_all()])
            priority = TaskPriority.from_string(priority_str)
            filtered = self.manager.filter_by_priority(priority)
            self.view.display_tasks(filtered, f"ЗАДАЧИ С ПРИОРИТЕТОМ: {priority.display_name}")
        
        elif choice == '3':
            keyword = self.view.get_input("Ключевое слово для поиска: ")
            filtered = self.manager.filter_by_title(keyword)
            self.view.display_tasks(filtered, f"ЗАДАЧИ, СОДЕРЖАЩИЕ: '{keyword}'")
    
    def _show_statistics(self):
        """Показать статистику"""
        stats = self.manager.get_statistics()
        self.view.display_statistics(stats)
    
    def _queue_menu(self):
        """Меню управления очередью задач"""
        while True:
            self.view.clear_screen()
            self.view.print_header("УПРАВЛЕНИЕ ОЧЕРЕДЬЮ ЗАДАЧ")
            
            queue_tasks = self.manager.get_queue_tasks()
            self.view.display_queue_tasks(queue_tasks)
            
            print("\n1. Добавить задачу в очередь")
            print("2. Обработать следующую задачу")
            print("3. Показать все задачи в очереди")
            print("0. Назад")
            
            choice = self.view.get_input("\nВыберите (0-3): ")
            
            if choice == '1':
                tasks = self.manager.get_all_tasks()
                if not tasks:
                    self.view.display_error("Нет задач для добавления в очередь!")
                else:
                    self.view.display_tasks(tasks, "ВЫБЕРИТЕ ЗАДАЧУ")
                    task_id = self.view.get_input("Введите ID задачи: ")
                    if self.manager.add_to_queue(task_id):
                        task = self.manager.get_task(task_id)
                        self.view.display_message(f"Задача '{task.title}' добавлена в очередь!")
                    else:
                        self.view.display_error("Не удалось добавить задачу в очередь!")
            
            elif choice == '2':
                task = self.manager.process_next_task()
                if task:
                    self.view.display_message(f"📌 Обработка задачи: {task.title}")
                    self.view.display_task_detail(task)
                    
                    complete = self.view.get_choice("Отметить как выполненную? (y/n): ", ['y', 'n'])
                    if complete == 'y':
                        self.manager.update_task(task.id, status='done')
                        self.view.display_message("Задача отмечена как выполненная!")
                else:
                    self.view.display_error("Очередь пуста!")
            
            elif choice == '3':
                queue_tasks = self.manager.get_queue_tasks()
                self.view.display_queue_tasks(queue_tasks)
            
            elif choice == '0':
                break
            
            self.view.wait_for_enter()
    
    def _undo_action(self):
        """Отменить последнее действие"""
        if self.manager.undo():
            self.view.display_message("Последнее действие отменено!")
        else:
            self.view.display_error("Нечего отменять!")
    
    def _exit_app(self):
        """Выйти из приложения"""
        self.storage.save(self.manager)
        self.view.display_message("Данные сохранены!")
        print("\n👋 До свидания!")
        self.running = False