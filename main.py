from nicegui import ui

# Simple test version to check if everything works
ui.label('Hello, Task Manager!')
ui.button('Click me!', on_click=lambda: ui.notify('Button clicked!'))

ui.run(port=8080, show=True)