import FreeSimpleGUI as fsg
import functions as functions1
#commit form remote repo github

#this too a dummy commit from remote repo
label1 = fsg.Text("Add Todo Item")
input1 = fsg.InputText(tooltip="Enter Todo",key="todo")
add_button=fsg.Button("Add")

list_box = fsg.Listbox(values=functions1.get_todos() ,key="todos_list",enable_events=True,size=[45,10])
Edit_button=fsg.Button("Edit")

window = fsg.Window("Todo App",layout=[[label1,input1,add_button],[list_box,Edit_button]])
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
    match(event):
        case"Edit":
            todo_edit = value['todos'][0]
            new_todo = value['todo']

            todos = functions1.get_todos()
            index = todos.index(todo_edit)
            todos[index] = new_todo
    

        case fsg.WIN_CLOSED:
            break


window.close()
