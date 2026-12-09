import FreeSimpleGUI as sg

sg.theme("DarkAmber")

layout = [
    [sg.Text("Виберіть команду:")],
    [sg.Button("Add")],
    [sg.Button("Show")],
]

window = sg.Window("To-do List", layout)

while True:
    event, values = window.read()

    if event == sg.WIN_CLOSED or event == "Вихід":
        break

    if event == "Add":
        

window.close()