import FreeSimpleGUI as GUI

print(f"Loading app.py -> {__name__}")

label = GUI.Text("Hello World")
input_box = GUI.InputText(key='-INPUT-', tooltip="input something")
goodbye_text = GUI.Text(key='-OUTPUT-', size=(40, 1))
add_button = GUI.Button("Add")
close_button = GUI.Button("Quit")

layout = [
    [label],
    [input_box],
    [goodbye_text],
    [add_button,close_button]
]

window = GUI.Window('Todo Tasks Manager',layout=layout)

while True:
    event, values = window.read()
    #check if user wants quit
    if event == GUI.WINDOW_CLOSED or event == 'Quit':
        break

    window['-OUTPUT-'].update('Hello ' + values['-INPUT-'])

window.close()