import tkinter as tk
from tkinter import ttk, messagebox

class DetailView:
    def __init__(self, root, controller, project, tiers):
        self.root = root
        self.controller = controller
        self.project = project
        self.tiers = tiers

        self.win = tk.Toplevel(root)
        self.win.title(f"รายละเอียดโครงการ {project['name']}")

        # Project detail
        tk.Label(self.win, text=project["name"], font=("Arial", 14, "bold")).pack(pady=5)
        tk.Label(self.win, text=f"เป้าหมาย: {project['goal']} บาท").pack()
        tk.Label(self.win, text=f"ระดมแล้ว: {project['current_amount']} บาท").pack()
        tk.Label(self.win, text=f"กำหนดสิ้นสุด: {project['deadline']}").pack(pady=5)

        # Reward tiers
        tk.Label(self.win, text="เลือก Reward Tier").pack()
        self.tier_var = tk.StringVar()
        self.tier_cb = ttk.Combobox(self.win, textvariable=self.tier_var)
        self.tier_cb["values"] = [
            f"{t['tier_id']}: {t['name']} (min {t['min_amount']}, เหลือ {t['remaining']})"
            for t in tiers
        ]
        self.tier_cb.pack(pady=5)

        # Amount entry
        tk.Label(self.win, text="จำนวนเงินที่สนับสนุน").pack()
        self.amount_entry = tk.Entry(self.win)
        self.amount_entry.pack(pady=5)

        tk.Button(self.win, text="สนับสนุน", command=self.make_pledge).pack(pady=10)

    def make_pledge(self):
        try:
            amount = int(self.amount_entry.get())
        except ValueError:
            messagebox.showerror("Error", "กรุณากรอกจำนวนเงินเป็นตัวเลข")
            return

        tier_id = None
        if self.tier_var.get():
            tier_id = self.tier_var.get().split(":")[0]  # ดึง tier_id

        result = self.controller.make_pledge(self.project["project_id"], amount, tier_id)

        if result["valid"]:
            messagebox.showinfo("Success", "การสนับสนุนสำเร็จ")
            self.win.destroy()
        else:
            messagebox.showerror("Rejected", result["error"])
