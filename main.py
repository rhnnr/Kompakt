import pyperclip
import tkinter as tk
import json

try:
    with open ("snippets.json", "r") as f:
        my_snippets = json.load(f)

except FileNotFoundError:
    my_snippets = {}

def get_inputContent():
    content = entryContent.get()
    title = entryTitle.get()
    my_snippets[title] = content
    
    with open("snippets.json", "w") as f:
        json.dump(my_snippets, f) 

    titleButton = tk.Button(root, text=title, width=25, command=lambda inside=content: copy_snippet(inside))
    titleButton.pack()

def copy_snippet(to_copy):
    pyperclip.copy(to_copy)


root = tk.Tk()
root.geometry("600x400")
root.configure(bg="#1e1e1e")

labelTitle = tk.Label(root, text="Title", bg="#1e1e1e", fg="#ffffff", font=("Cambria", 12))
labelTitle.pack()

entryTitle = tk.Entry(root, width=50, bg="#141414", fg="#FFFFFF", relief="flat", font=("Consolas", 12))
entryTitle.pack()

labelText = tk.Label(root, text="Content", bg="#1e1e1e", fg="#ffffff", font=("Cambria", 12))
labelText.pack()

entryContent = tk.Entry(root, width=50, bg="#141414", fg="#FFFFFF", relief="flat", font=("Consolas", 12))
entryContent.pack()

saveButton = tk.Button(root, text="Save Snippet", width=25, command=get_inputContent, relief="flat", bd=1, bg="#161616", fg="#ffffff", font=("Consolas", 12))
saveButton.pack()

for title, content in my_snippets.items():
    snippetButton = tk.Button(root, text=title, width=25, command=lambda inside=content: copy_snippet(inside))
    snippetButton.pack()

root.mainloop()