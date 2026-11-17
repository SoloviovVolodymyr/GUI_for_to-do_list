import FreeSimpleGUI as sg

# Встановлюємо тему оформлення (наприклад, темну)
sg.theme("DarkAmber")

# Описуємо макет (layout) вікна за допомогою списків
layout = [
    [sg.Text("Будь ласка, введіть ваше ім'я:")],
    [sg.InputText(key="-INPUT-")],
    [sg.Button("Ok"), sg.Button("Вихід")],
]

# Створюємо вікно
window = sg.Window("Моє перше вікно FreeSimpleGUI", layout)

# Головний цикл обробки подій
while True:
    event, values = window.read()  # Читаємо події та значення з вікна

    # Якщо користувач натиснув хрестик або кнопку «Вихід»
    if event == sg.WIN_CLOSED or event == "Вихід":
        break

    # Якщо натиснуто кнопку «Ok»
    if event == "Ok":
        name = values["-INPUT-"]
        sg.popup(f"Привіт, {name}!", title="Вітання")

# Закриваємо вікно після виходу з циклу
window.close()