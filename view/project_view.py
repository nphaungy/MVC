import tkinter as tk
from tkinter import ttk

class ProjectView:
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        # Search bar
        search_frame = tk.Frame(self.frame)
        search_frame.pack(fill="x", pady=5)

        tk.Label(search_frame, text="ค้นหา:").pack(side="left")
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side="left", padx=5)

        # Category filter
        tk.Label(search_frame, text="หมวดหมู่:").pack(side="left")
        self.category_var = tk.StringVar()
        self.category_cb = ttk.Combobox(
            search_frame, textvariable=self.category_var,
            values=["", "Technology", "Environment", "Education"]
        )
        self.category_cb.pack(side="left", padx=5)

        # Sort order
        tk.Label(search_frame, text="เรียงโดย:").pack(side="left")
        self.sort_var = tk.StringVar()
        self.sort_cb = ttk.Combobox(
            search_frame, textvariable=self.sort_var,
            values=["newest", "deadline", "most_funded"]
        )
        self.sort_cb.current(0)
        self.sort_cb.pack(side="left", padx=5)

        tk.Button(search_frame, text="ค้นหา", command=self.search).pack(side="left", padx=5)

        # Project list + Scrollbars
        xsb = tk.Scrollbar(self.frame, orient="horizontal")
        ysb = tk.Scrollbar(self.frame, orient="vertical")

        self.project_listbox = tk.Listbox(
            self.frame, width=120,
            xscrollcommand=xsb.set, yscrollcommand=ysb.set
        )

        ysb.config(command=self.project_listbox.yview)
        xsb.config(command=self.project_listbox.xview)

        ysb.pack(side="right", fill="y")
        xsb.pack(side="bottom", fill="x")
        self.project_listbox.pack(fill="both", expand=True, padx=10, pady=5)

        self.project_listbox.bind("<Double-Button-1>", self.on_select_project)

    def load_projects(self, projects):
        self.project_listbox.delete(0, tk.END)
        for p in projects:
            created_at = p.get("created_at", "N/A")
            deadline = p.get("deadline", "N/A")
            text = (
                f"[{p['project_id']}] {p['name']} "
                f"- {p['current_amount']}/{p['goal']} "
                f"(สร้างเมื่อ {created_at}, หมดเขต {deadline})"
            )
            self.project_listbox.insert(tk.END, text)

    def search(self):
        query = self.search_entry.get()
        category = self.category_var.get()
        sort_by = self.sort_var.get()
        self.controller.search_projects(query, category, sort_by)

    def on_select_project(self, event):
        selection = self.project_listbox.curselection()
        if not selection:
            return
        text = self.project_listbox.get(selection[0])
        project_id = text.split("]")[0].strip("[")
        self.controller.show_detail(project_id)
