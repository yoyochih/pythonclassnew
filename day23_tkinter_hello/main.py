import tkinter as tk

def on_click():
    label.config(text="Hello")

root = tk.Tk()
root.title("Hello GUI")
root.geometry("300x150")

label = tk.Label(root, text="點按鈕試試")
label.pack(pady=10)

btn = tk.Button(root, text="Click", command=on_click)
btn.pack(pady=10)

root.mainloop()