from db import main_db
import flet as ft

def main(page: ft.Page):
    page.title = "To-Do App"
    page.theme_mode = ft.ThemeMode.LIGHT
    
    task_list = ft.Column(spacing = 30)
    
    def load_task():
        task_list.controls.clear()
        for task_id, task_text in main_db.get_tasks():
            task_list.controls.append(create_task_row(task_id=task_id, task_text=task_text))
        page.update()
    
    
    def create_task_row(task_id, task_text):
        task_field = ft.TextField(value=task_text, read_only=True, expand=True)
        
        def enable_edit(_):
            task_field.read_only = False
            task_field.update()
            
            
        
        enable_button = ft.IconButton(icon = ft.Icons.EDIT, tooltip="Edit Task", on_click= enable_edit, icon_color= ft.Colors.ORANGE_500)
        
        def save_task(_):
            main_db.update_task(task_id = task_id, new_task=task_field.value)
            task_field.read_only = True
            task_field.update()
            page.update()
        
        save_button = ft.IconButton(icon = ft.Icons.SAVE_ALT_ROUNDED, tooltip="Save Task", icon_color= ft.Colors.GREEN_500, on_click = save_task)
        
        def delete_task(_):
            main_db.delete_task(task_id )
            load_task()
            page.update()
        
        delete_button = ft.IconButton(icon = ft.Icons.DELETE, tooltip="Delete Task", icon_color= ft.Colors.RED_500, on_click = delete_task)
        
        return ft.Row([task_field, enable_button, save_button, delete_button], alignment= ft.MainAxisAlignment.SPACE_BETWEEN)
    
    def add_task(_):
        if task_input.value:
            task = task_input.value
            task_id = main_db.add_task(task)
            task_list.controls.append(create_task_row(task_id=task_id, task_text=task))
            
            task_input.value = ''
            page.update()
            
    task_input = ft.TextField(label="Enter a new task", expand=True)
    add_button = ft.IconButton(icon = ft.Icons.ADD, tooltip="Add Task", on_click=add_task)
    
    page.add(
        ft.Row([task_input, add_button]), task_list
    )
    
    load_task()

if __name__ == "__main__":
    main_db.init_db()
    
    
    ft.app(target=main)