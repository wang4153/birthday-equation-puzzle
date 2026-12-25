# birthday_eq_gui.py
import tkinter as tk
from tkinter import ttk, messagebox
import random
from datetime import datetime

current_puzzle = {"month": None, "day": None, "eq1": None, "eq2": None}


def validate_birthday(month, day):
    try:
        datetime(2000, month, day)
        return True
    except ValueError:
        return False


def fmt_term(coef, var, is_first):
    if coef == 0:
        return ""
    sign = ("-" if coef < 0 else "") if is_first else (" - " if coef < 0 else " + ")
    abs_coef = abs(coef)
    if var == "":
        return f"{sign}{abs_coef}"
    if abs_coef == 1:
        return f"{sign}{var}"
    return f"{sign}{abs_coef}{var}"


def format_poly(terms):
    parts = []
    for coef, var in terms:
        if coef == 0:
            continue
        parts.append(fmt_term(coef, var, is_first=(len(parts) == 0)))
    return "".join(parts) if parts else "0"


# 第一条展开: (x - M)(y - D) = xy - D*x - M*y + M*D = 0
def build_eq1(month, day):
    return format_poly([
        (1, "xy"),
        (-day, "x"),
        (-month, "y"),
        (month * day, ""),
    ]) + " = 0"


# 第二条展开: y - D = k(x - M)^2
# k*x^2 - 2kM*x - y + k*M^2 + D = 0
def build_eq2(month, day, k):
    M, D = month, day
    terms = [
        (k, "x²"),
        (-2 * k * M, "x"),
        (-1, "y"),
        (k * M * M + D, ""),
    ]
    return format_poly(terms) + " = 0"


def on_generate():
    try:
        month = int(month_var.get())
        day = int(day_var.get())
    except ValueError:
        messagebox.showerror("错误", "请输入整数月份和日期")
        return

    if not validate_birthday(month, day):
        messagebox.showerror("错误", f"非法日期: {month}-{day}")
        return

    k = random.choice([-3, -2, -1, 1, 2, 3])

    eq1 = build_eq1(month, day)
    eq2 = build_eq2(month, day, k)

    current_puzzle.update(month=month, day=day, eq1=eq1, eq2=eq2)

    output_text.delete("1.0", tk.END)
    output_text.insert(
        tk.END,
        "请解下面方程组：x 表示月份，y 表示日期。\n\n"
        f"(1) {eq1}\n"
        f"(2) {eq2}\n\n"
        "点击「显示答案」查看答案。",
    )


def on_reveal():
    if current_puzzle["month"] is None:
        messagebox.showinfo("提示", "请先生成式子")
        return

    m, d = current_puzzle["month"], current_puzzle["day"]
    output_text.delete("1.0", tk.END)
    output_text.insert(
        tk.END,
        "请解下面方程组：x 表示月份，y 表示日期。\n\n"
        f"(1) {current_puzzle['eq1']}\n"
        f"(2) {current_puzzle['eq2']}\n\n"
        f"唯一解：x = {m}, y = {d}\n即生日为 {m} 月 {d} 日。",
    )


root = tk.Tk()
root.title("生日方程生成器")
root.geometry("760x540")

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

input_frame = ttk.LabelFrame(frame, text="输入生日", padding=10)
input_frame.pack(fill="x")

ttk.Label(input_frame, text="月份:").grid(row=0, column=0, sticky="w")
month_var = tk.StringVar()
ttk.Entry(input_frame, textvariable=month_var, width=6).grid(row=0, column=1, padx=4)

ttk.Label(input_frame, text="日期:").grid(row=0, column=2, sticky="w")
day_var = tk.StringVar()
ttk.Entry(input_frame, textvariable=day_var, width=6).grid(row=0, column=3, padx=4)

btn_frame = ttk.Frame(frame)
btn_frame.pack(fill="x", pady=8)
ttk.Button(btn_frame, text="生成方程", command=on_generate).pack(side="left", padx=4)
ttk.Button(btn_frame, text="显示答案", command=on_reveal).pack(side="left", padx=4)

output_text = tk.Text(frame, wrap="word", font=("Consolas", 12))
output_text.pack(fill="both", expand=True)
output_text.insert(tk.END, "输入生日，点击「生成方程」查看方程组。")

root.mainloop()