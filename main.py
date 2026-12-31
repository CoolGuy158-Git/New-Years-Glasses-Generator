import tkinter as tk
from make_int import make_output
import secrets
import os
from PIL import ImageGrab

root = tk.Tk()
root.attributes('-fullscreen', True)
root.configure(background='gray')
canvas = tk.Canvas(root, width=500, height=400, bg='white', borderwidth=10, relief='ridge')
canvas.pack()
root.bind('<Escape>', lambda e: root.quit())
menubar = tk.Frame(root, bg='#2c2c3b', borderwidth=10, relief='ridge', width=550, height=50)
menubar.pack(pady=40)
menubar.pack_propagate(False)

year = tk.IntVar(value=2027)
year_seletc = tk.Spinbox(menubar, from_=2000, to=2999, width=8, textvariable=year, bg="#1d1d26", fg="white", justify="center", relief="ridge", buttonbackground="#242433")
year_seletc.pack(padx=5, pady=5, side="left")

def make_output_now():
    canvas.delete("all")
    make_output(canvas, year_seletc.get())
def clear():
    canvas.delete("all")
def print_canva_contents():
    canvas.update()
    x = canvas.winfo_rootx()+220
    y = canvas.winfo_rooty()
    w = canvas.winfo_width()
    h = canvas.winfo_height()
    img = ImageGrab.grab((x, y, x+w, y+h+100))
    image_name = f"Glasses{year_seletc.get()}_{secrets.token_hex(4)}.png"
    img.save(image_name)
    os.startfile(image_name, "print")
year_ok_button = tk.Button(menubar, text="Enter", bg="#1d1d26", fg="white", activebackground="#1d1d26", activeforeground="white", command=make_output_now)
year_ok_button.pack(padx=5, pady=5, side="left")

clear_button = tk.Button(menubar, text="Clear", bg="#1d1d26", fg="white", activebackground="#1d1d26", activeforeground="white", command=clear)
clear_button.pack(padx=5, pady=5, side="left")

print_button = tk.Button(menubar, text="Print", bg="#1d1d26", fg="white", activebackground="#1d1d26", activeforeground="white", command=print_canva_contents)
print_button.pack(padx=5, pady=5, side="left")
root.mainloop()