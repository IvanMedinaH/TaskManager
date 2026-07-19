import  FreeSimpleGUI as sg
from FreeSimpleGUI import window as Screen

label = sg.Text("Hello World")
input_box = sg.InputText(tooltip="input something")
add_button = sg.Button("Add")


window= Screen.Window('Todo - App', layout=[[label],[input_box],[add_button]])
window.read()
window.close()