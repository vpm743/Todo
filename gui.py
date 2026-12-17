import FreeSimpleGUI as fsg
#todo App
#addded this from local files
#new Commit
lable = fsg.Text("Write ToDo")
input_field = fsg.InputText()
enter_button = fsg.Button("Add")

window = fsg.Window(title="My Todo", layout =[[lable],[input_field],[enter_button]])
window.read()
window.close()
