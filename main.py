#!/usr/bin/env python3
"""
Task Manager Application
Author: p0lt1nn1k
Version: 1.0.0
"""

from controllers.menu_controller import MenuController

def main():
    """Главная функция запуска приложения"""
    app = MenuController()
    app.run()

if __name__ == "__main__":
    main()