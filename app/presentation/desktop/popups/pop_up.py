import FreeSimpleGUI as GUI

#TODO refactor the show to specialize the methods
# the idea is to have show_create_dialog. show_delete_dialog etc...
class PopUpDialog:
    def show(self,title:str,text:str,values, isCreating:bool):
            window = GUI.Window(title,
                                layout=self.is_creating_popup_window(is_creating=isCreating,label=text),
                                modal = True,
                                finalize = True
                                )
            while True:
                event, values = window.read()
                if event in (GUI.WIN_CLOSED,"Cancel" ):
                    window.close()
                    return None
                if event == "OK":
                    name = values["-TASKNAME-"]
                    priority = values["-PRIORITY-"]
                    window.close()
                    return name, priority

    def is_creating_popup_window(self,is_creating:bool, label:str) -> list:
        layout = []
        if  is_creating:
            layout = [[GUI.Text("Enter a task name:")],
                      [GUI.Input(key="-TASKNAME-")],

                      [GUI.Text("Enter the priority of the task:")],
                      [GUI.Input(key="-PRIORITY-")],
                      [GUI.Text("Priority: [high / medium / low]-[h/m/l]",font=('helvetica',8))],
                      [GUI.Push(), GUI.OK(), GUI.Cancel()]
                      ]
        else:
            layout = [[GUI.Text(label)],
                      [GUI.Input(key="-TASKNAME-")],
                      [GUI.Push(), GUI.OK(), GUI.Cancel()]
                      ]
        return layout
