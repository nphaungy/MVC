from .database import Database
from datetime import datetime

class Project:
    
    def __init__(self, db: Database):
        self.db = db

    def get_all_projects(self):
        return self.db.read_csv("projects.csv")

    def get_project_by_id(self, project_id: str):
        projects = self.db.read_csv("projects.csv")
        for p in projects:
            if p["project_id"] == project_id:
                return p
        return None

    def update_project_amount(self, project_id: str, amount: int):
        projects = self.db.read_csv("projects.csv")
        for p in projects:
            if p["project_id"] == project_id:
                p["current_amount"] = str(int(p["current_amount"]) + amount)
                break
        fieldnames = ["project_id", "name", "goal", "deadline", "current_amount", "category", "created_at"]
        self.db.write_csv("projects.csv", projects,fieldnames)

    def search_projects(self, query: str = "", category: str = "", sort_by: str = "newest"):
        projects = self.db.read_csv("projects.csv")

        # filter by query
        if query:
            projects = [p for p in projects if query.lower() in p["name"].lower()]

        # filter by category
        if category:
            projects = [p for p in projects if p.get("category", "").lower() == category.lower()]

        # sort order
        if sort_by == "newest":
            projects.sort(
                key=lambda p: datetime.strptime(p["created_at"], "%Y-%m-%d"),
                reverse=True
            )
        elif sort_by == "deadline":
            projects.sort(key=lambda p: datetime.strptime(p["deadline"], "%Y-%m-%d"))
        elif sort_by == "most_funded":
            projects.sort(key=lambda p: int(p["current_amount"]), reverse=True)

        return projects
