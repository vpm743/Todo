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
    event, values = window.read()
    if event == fsg.WIN_CLOSED:
        break

    if event == "Add":
        new_todo = values["todo"].strip()
        if new_todo:
            todos = functions1.get_todos()
            todos.append(new_todo + "\n")
            functions1.write_todos(todos)
            window["todos_list"].update(values=todos)
            window["todo"].update(value="")

    elif event == "Edit":
        selected_todos = values.get("todos_list", [])
        new_todo = values["todo"].strip()
        if selected_todos and new_todo:
            todos = functions1.get_todos()
            old_todo = selected_todos[0]
            if old_todo in todos:
                index = todos.index(old_todo)
                todos[index] = new_todo + "\n"
                functions1.write_todos(todos)
                window["todos_list"].update(values=todos)
                window["todo"].update(value="")


window.close()
