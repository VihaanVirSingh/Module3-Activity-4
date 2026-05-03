import tkinter as tk
root = tk.Tk()

root.title("My First application with Tkinter")
root.geometry("1080x720")
label = tk.Label(root, text="Hi, welcome to my first application with Tkinter!", font=("Arial", 24), fg="black", bg="white")
label.pack(pady=10)
entry = tk.Entry(root, font=("Arial", 18), fg="black", bg="white")
entry.pack(pady=10)
button = tk.Button(root, text="Click me!", font=("Arial", 18), fg="green", bg="red")
button.pack(pady=10)

frame = tk.Frame(master=root, relief=tk.RAISED, borderwidth=5)
frame.pack()
lable  = tk.Label(master=frame, text="This is a frame", font=("Arial", 18), fg="black", bg="white")
lable.pack()

textbox = tk.Text(master=frame, font=("Arial", 18), fg="black", bg="white", height=5)
textbox.pack()
textbox.insert("1.0", "Das ist mein Textfeld")

root.mainloop()