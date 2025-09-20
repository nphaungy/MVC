from datetime import datetime
from typing import Dict
from .database import Database
from collections import Counter

class Pledge:
    def __init__(self, db: Database):
        self.db = db

    def create_pledge(self, user_id: str, project_id: str, amount: int, tier_id: str = None) -> Dict:
        """ business rules:
        - deadline ต้องไม่หมดอายุ
        - จำนวนเงินต้องมากกว่าหรือเท่ากับ min_amount ของ tier ถ้าเลือก tier
        - quota ของ tier ต้องเหลือ
        """
        validation_result = self.validate_pledge(project_id, amount, tier_id)
        pledge_id = str(len(self.db.read_csv("pledges.csv")) + 1)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "SUCCESS" if validation_result["valid"] else "REJECTED"
        pledge = {
            "pledge_id": pledge_id,
            "user_id": user_id,
            "project_id": project_id,
            "amount": str(amount),
            "tier_id": tier_id or "",
            "timestamp": timestamp,
            "status": status
        }
        fieldnames = ["pledge_id", "user_id", "project_id", "amount", "tier_id", "timestamp", "status"]
        self.db.append_csv("pledges.csv", pledge, fieldnames)
        # อัปเดต project amount และ quota ถ้า pledge สำเร็จ
        if validation_result["valid"]:
            from .project import Project
            from .reward_tier import RewardTier
            project_model = Project(self.db)
            project_model.update_project_amount(project_id, amount)
            if tier_id:
                tier_model = RewardTier(self.db)
                tier_model.update_tier_remaining(tier_id)
        return {**pledge, **validation_result}
    def validate_pledge(self, project_id: str, amount: int, tier_id: str = None) -> Dict:
        from .project import Project
        from .reward_tier import RewardTier
        project_model = Project(self.db)
        tier_model = RewardTier(self.db)
        # ตรวจสอบว่า project มีอยู่จริง
        project = project_model.get_project_by_id(project_id)
        if not project:
            return {"valid": False, "error": "Project not found"}
        # ตรวจสอบ deadline
        deadline = datetime.strptime(project["deadline"], "%Y-%m-%d")
        if deadline <= datetime.now():
            return {"valid": False, "error": "Project deadline has passed"}
        # ตรวจสอบ tier 
        if tier_id:
            tier = tier_model.get_tier_by_id(tier_id)
            if not tier:
                return {"valid": False, "error": "Reward tier not found"}
            if tier["project_id"] != project_id:
                return {"valid": False, "error": "Reward tier doesn't belong to this project"}
            if amount < int(tier["min_amount"]):
                return {
                    "valid": False,
                    "error": f"Amount must be at least {tier['min_amount']} for this reward"
                }
            if int(tier["remaining"]) <= 0:
                return {"valid": False, "error": "No quota remaining for this reward tier"}
        return {"valid": True}
    def get_pledge_statistics(self) -> Dict:
        """
        คืนค่าจำนวนการสนับสนุนที่ SUCCESS / REJECTED และ total
        """
        pledges = self.db.read_csv("pledges.csv")
        successfull = len([p for p in pledges if p["status"] == "SUCCESS"])
        rejected = len([p for p in pledges if p["status"] == "REJECTED"])

        return {
            "successfull": successfull,
            "rejected": rejected,
            "total": successfull + rejected
        }
