import FreeSimpleGUI as fsg
import functions as functions1

label1 = fsg.Text("Add Todo Item")
input1 = fsg.InputText(tooltip="Enter Todo",key="todo")
add_button=fsg.Button("Add")

window = fsg.Window("Todo App",layout=[[label1,input1,add_button]])
while True:
    event,value = window.read()
    print(event)
    print(value)
    match(event):
        case "Add":
            todos = functions1.get_todos()
            new_todo = value["todo"] + "\n"
            todos.append(new_todo)
            functions1.write_todos(todos)

        case fsg.WIN_CLOSED:
            break
    

window.close()