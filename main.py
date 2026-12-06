import tkinter as tk

root = tk.Tk()
root.title("Калькулятор")
root.configure(bg="black")

equation = tk.StringVar(value="0")

# Контейнер с большим отступом сверху (180), который толкает всё вниз
main_box = tk.Frame(root, bg="black")
main_box.pack(expand=True, fill="both", padx=12, pady=(180, 25))

# Экран вывода цифр
display = tk.Label(
    main_box,
    textvariable=equation,
    font=("Arial", 50, "bold"),
    bg="black",
    fg="white",
    anchor="e",
    padx=18,
    pady=10
)
display.pack(fill="x")

def on_click(char):
    current = equation.get()
    if char == "AC":
        equation.set("0")
    elif char == "=":
        try:
            expr = current.replace("×", "*").replace("÷", "/")
            ans = eval(expr)
            equation.set(str(int(ans) if ans == int(ans) else round(ans, 6)))
        except Exception:
            equation.set("Ошибка")
    else:
        if current in ("0", "Ошибка"):
            equation.set(char)
        else:
            equation.set(current + char)

buttons = [
    ["AC", "(", ")", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

btn_frame = tk.Frame(main_box, bg="black")
btn_frame.pack(expand=True, fill="both")

def create_round_button(parent, text, bg_color, is_wide=False):
    canvas = tk.Canvas(parent, bg="black", highlightthickness=0)
    
    def draw(event=None):
        canvas.delete("all")
        w, h = canvas.winfo_width(), canvas.winfo_height()
        if w <= 1 or h <= 1:
            return
        
        diameter = min(w, h) * 0.80
        
        if is_wide:
            pad_x = (w - (w * 0.88)) / 2
            pad_y = (h - diameter) / 2
            x1, y1 = pad_x, pad_y
            x2, y2 = w - pad_x, h - pad_y
            r = diameter / 2
            
            canvas.create_oval(x1, y1, x1 + diameter, y2, fill=bg_color, outline="", tags="shape")
            canvas.create_oval(x2 - diameter, y1, x2, y2, fill=bg_color, outline="", tags="shape")
            canvas.create_rectangle(x1 + r, y1, x2 - r, y2, fill=bg_color, outline="", tags="shape")
        else:
            x1 = (w - diameter) / 2
            y1 = (h - diameter) / 2
            canvas.create_oval(x1, y1, x1 + diameter, y1 + diameter, fill=bg_color, outline="", tags="shape")
            
        canvas.create_text(w / 2, h / 2, text=text, fill="white", font=("Arial", 20, "bold"))

    def on_press(event):
        canvas.itemconfig("shape", fill="#7A7A7A")
        
    def on_release(event):
        canvas.itemconfig("shape", fill=bg_color)
        on_click(text)

    canvas.bind("<Configure>", draw)
    canvas.bind("<Button-1>", on_press)
    canvas.bind("<ButtonRelease-1>", on_release)
    return canvas

for r_idx, row in enumerate(buttons):
    btn_frame.rowconfigure(r_idx, weight=1)
    for c_idx, char in enumerate(row):
        btn_frame.columnconfigure(c_idx, weight=1)
        
        if char in ("÷", "×", "-", "+", "="):
            bg_color = "#FF9500"
        elif char in ("AC", "(", ")"):
            bg_color = "#505050"
        else:
            bg_color = "#2C2C2E"

        if char == "0":
            btn = create_round_button(btn_frame, char, bg_color, is_wide=True)
            btn.grid(row=r_idx, column=0, columnspan=2, sticky="nsew")
        elif char in (".", "="):
            btn = create_round_button(btn_frame, char, bg_color)
            btn.grid(row=r_idx, column=c_idx + 1, sticky="nsew")
        else:
            btn = create_round_button(btn_frame, char, bg_color)
            btn.grid(row=r_idx, column=c_idx, sticky="nsew")

root.mainloop()