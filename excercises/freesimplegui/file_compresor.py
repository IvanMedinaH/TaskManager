import FreeSimpleGUI as GUI

label = GUI.Text("Select a file to be compressed")
file_button = GUI.FileBrowse(
    button_text="Select a file to be compressed",
    size=(150,25)
)
file_destination = GUI.FileBrowse(
    button_text="Select destination folder",
    size=(150,25)
)
compress_button = GUI.Button("Compress")

layout = [
    [label],
    [[file_button],[file_destination]],
    [compress_button]
]
window = GUI.Window(
    title="File Compressor",
    size=(300, 140),          # (Width, Height) in pixels
    location=(200, 200),
    resizable=True,
    layout=layout)
while True:
    event, values = window.read()
    if event == GUI.EVENT_EXIT:
        break

    window.close()