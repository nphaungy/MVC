import tkinter as tk
from tkinter import messagebox
from model.database import Database
from model.project import Project
from model.reward_tier import RewardTier
from model.pledge import Pledge
from model.user import User
from view.project_view import ProjectView
from view.detail_view import DetailView
from view.statistics_view import StatisticsView


class GUIController:
    def __init__(self, root):
        self.root = root
        self.root.title("Crowdfunding System (Tkinter MVC)")
        # Models
        self.db = Database()
        self.project_model = Project(self.db)
        self.tier_model = RewardTier(self.db)
        self.pledge_model = Pledge(self.db)
        self.user_model = User(self.db)

        self.current_user = None
        self.project_view = None

        #  Menu
        menubar = tk.Menu(self.root)

        # Account menu
        account_menu = tk.Menu(menubar, tearoff=0)
        account_menu.add_command(label="Login", command=self.login_window)
        account_menu.add_command(label="Logout", command=self.logout)
        menubar.add_cascade(label="Account", menu=account_menu)

        # Statistics menu
        stats_menu = tk.Menu(menubar, tearoff=0)
        stats_menu.add_command(label="ดูสถิติ", command=self.show_statistics)
        menubar.add_cascade(label="Statistics", menu=stats_menu)

        self.root.config(menu=menubar)

        # เริ่มต้นที่หน้า Login
        self.login_window()

    # Auth
    def login_window(self):
        win = tk.Toplevel(self.root)
        win.title("Login")
        win.grab_set()

        tk.Label(win, text="Username").pack()
        username_entry = tk.Entry(win)
        username_entry.pack()
        tk.Label(win, text="Password").pack()
        password_entry = tk.Entry(win, show="*")
        password_entry.pack()

        def do_login():
            username = username_entry.get()
            password = password_entry.get()
            if self.user_model.login(username, password):
                self.current_user = self.user_model.get_current_user()
                messagebox.showinfo("Login", f"ยินดีต้อนรับ {self.current_user['username']}")
                win.destroy()
                self.project_view = ProjectView(self.root, self)
                self.load_all_projects()
            else:
                messagebox.showerror("Login", "ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง")

        tk.Button(win, text="Login", command=do_login).pack(pady=5)
    def logout(self):
        self.user_model.logout()
        self.current_user = None
        messagebox.showinfo("Logout", "ออกจากระบบแล้ว")
        if self.project_view:
            self.project_view.frame.destroy()
            self.project_view = None
    # Project
    def load_all_projects(self):
        projects = self.project_model.get_all_projects()
        self.project_view.load_projects(projects)

    def search_projects(self, query="", category="", sort_by="newest"):
        projects = self.project_model.search_projects(query, category, sort_by)
        self.project_view.load_projects(projects)

    def show_detail(self, project_id):
        project = self.project_model.get_project_by_id(project_id)
        tiers = self.tier_model.get_tiers_by_project(project_id)
        DetailView(self.root, self, project, tiers)

    def make_pledge(self, project_id, amount, tier_id=None):
        if not self.current_user:
            return {"valid": False, "error": "กรุณาเข้าสู่ระบบก่อน"}
        return self.pledge_model.create_pledge(
            self.current_user["user_id"], project_id, amount, tier_id
        )

    def show_statistics(self):
        stats = self.pledge_model.get_pledge_statistics()
        StatisticsView(self.root, stats)
