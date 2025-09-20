from typing import Optional,List,Dict
from .database import Database
class User:
    def __init__(self,db:Database):
        self.db = db
        self.current_user = None
    def login(self,username:str,password:str)->bool:
        users = self.db.read_csv("users.csv")
        for user in users:
            if user["username"] == username and user["password"] == password:
                self.current_user = user
                return True
        return False
    def logout(self):
        self.current_user = None
    def get_current_user(self) -> Optional[Dict]:
        return self.current_user
    def is_logged_in(self) -> bool:
        return self.current_user is not None