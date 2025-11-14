from nicegui import ui

# Simple test version
ui.label('Hello, Task Manager!')
ui.button('Click me!', on_click=lambda: ui.notify('Button clicked!'))

ui.run(port=8080, show=True)