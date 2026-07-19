import FreeSimpleGUI as GUI

menu_def = [
            ['&Tasks', [
                'New Task::new_task',
                'Edit Task::edit_task',
                'Delete Task::delete_task',
                'Exit::exit']],
           #['&Edit', ['Edit Me', 'Special', 'Normal', ['Normal1', 'Normal2'], 'Undo']],
           #['!Disabled', ['Special', 'Normal', ['Normal1', 'Normal2'], 'Undo']],
           #['&Toolbar', ['---', 'Command &1::Command_Key', 'Command &2', '---', 'Command &3', 'Command &4']],
            ['&Help', [
                'About::about'
            ]]
        ]

top_menu = GUI.Menu(menu_definition= menu_def, key='main_menu')