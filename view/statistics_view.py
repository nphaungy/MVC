import tkinter as tk

class StatisticsView:
    def __init__(self, master, stats):
        win = tk.Toplevel(master)
        win.title("สถิติการสนับสนุน")
        tk.Label(win, text="สถิติการสนับสนุน", font=("Arial", 16)).pack(pady=10)
        tk.Label(win, text=f"รวมทั้งหมด: {stats['total']}").pack()
        tk.Label(win, text=f"สำเร็จ: {stats['successfull']}").pack()
        tk.Label(win, text=f"ถูกปฏิเสธ: {stats['rejected']}").pack()
