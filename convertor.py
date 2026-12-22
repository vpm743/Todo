import FreeSimpleGUI as fsg
import functions as functions1

label1 = fsg.Text("Select file to convert")
input1 = fsg.Input()
choose1=fsg.FileBrowse("Choose")


label2 = fsg.Text("Select Destination folder")
input2 = fsg.Input()
choose2=fsg.FolderBrowse("Choose")

window = fsg.Window("File Convertor",layout=[[label1,input1,choose1],[label2,input2,choose2]])
window.read()
window.close()