from db import main_db
import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "To-Do App"
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column(spacing=12)

    def load_task():
        task_list.controls.clear()
        for task_id, task_text, created_at in main_db.get_tasks():
            task_list.controls.append(create_task_row(task_id=task_id, task_text=task_text, created_at=created_at))
        page.update()

    def create_task_row(task_id, task_text, created_at):
        task_field = ft.TextField(value=task_text, read_only=True, expand=True)

        def enable_edit(_):
            task_field.read_only = False
            task_field.update()

        enable_button = ft.IconButton(icon=ft.Icons.EDIT, tooltip="Edit Task", on_click=enable_edit, icon_color=ft.Colors.ORANGE_500)

        def save_task(_):
            main_db.update_task(task_id=task_id, new_task=task_field.value)
            task_field.read_only = True
            task_field.update()
            page.update()

        save_button = ft.IconButton(icon=ft.Icons.SAVE_ALT_ROUNDED, tooltip="Save Task", icon_color=ft.Colors.GREEN_500, on_click=save_task)

        def delete_task_click(_):
            main_db.delete_task(task_id)
            load_task()

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, tooltip="Delete Task", icon_color=ft.Colors.RED_500, on_click=delete_task_click)

        date_text = ft.Text(created_at or "", size=12, color=ft.Colors.GREY)

        row = ft.Row([task_field, enable_button, save_button, delete_button], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        return ft.Column([row, date_text], tight=True)

    def add_task_click(_):
        if task_input.value:
            task = task_input.value
            task_id = main_db.add_task(task)
            load_task()
            task_input.value = ''
            page.update()

    def delete_all_click(_):
        main_db.delete_all_tasks()
        load_task()

    task_input = ft.TextField(label="Enter a new task", expand=True)
    add_button = ft.IconButton(icon=ft.Icons.ADD, tooltip="Add Task", on_click=add_task_click)

    delete_all_button = ft.ElevatedButton("Удалить все задачи", icon=ft.Icons.DELETE, on_click=delete_all_click, bgcolor=ft.Colors.RED_50)

    page.add(
        ft.Row([task_input, add_button]),
        task_list,
        ft.Divider(),
        ft.Row([delete_all_button], alignment=ft.MainAxisAlignment.END)
    )

    load_task()

if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)
