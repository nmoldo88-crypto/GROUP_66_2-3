from datetime import datetime

from unicodedata import name

from anyio import current_time
import flet as ft 

def main_page(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.title = "My first app"


    # name_flet = ft.Text(value="Nurdoolot", color=ft.Colors.BLUE)
    text_hello = ft.Text(value="Hello world", color=ft.Colors.GREEN, size=30)

    
    # print(name_flet.value)
    # print(name_flet.color)
    
    

    # ft.ElevatedButton
    # ft.TextButton
    # ft.IconButton
    def on_button_click(_):
        print(name_input.value)


       

        if name_input.value:
            name = name_input.value.strip()
            # text_hello.value = f"Hello {name}"
            current_time = datetime.now().strftime("%Y:%m:%d - %H:%M:%S")
            text_hello.value = f"{current_time} - Привет, {name}!"
            name_input.value = None
            text_hello.color = None

        else:
            text_hello.value = "type your name"
            text_hello.color = ft.Colors.RED

    name_input = ft.TextField(on_submit=on_button_click)

    button_elevated = ft.ElevatedButton("send", icon=ft.Icons.SEND, on_click=on_button_click)

   
    # button_text = ft.TextButton("send")
    # button_icon = ft.IconButton(icon=ft.Icons.SEND)
    page.add(text_hello, name_input, button_elevated)



# ft.run(main_page, view=ft.AppView.WEB_BROWSER)
ft.run(main_page)
