from tkinter import *

window = Tk()
window.title("Project 2")
window.geometry("360x640")
window.config(bg="#FEF7FF")

message = Label(window, text="Changes saved", bg="#322F35", fg="white",
                anchor="w", padx=15, pady=12)
timer = None


def save():
    global timer
    if timer:
        window.after_cancel(timer)
    message.pack(side=BOTTOM, fill=X, padx=12, pady=12)
    timer = window.after(4000, message.pack_forget)


btn = Button(window, text="Save Changes", bg="#6750A4", fg="white",
             padx=20, pady=8, bd=0, command=save)
btn.pack(anchor="w", padx=16, pady=16)

window.mainloop()
