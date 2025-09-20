from typing import List, Dict, Optional
from .database import Database
class RewardTier:
    def __init__(self, db: Database):
        self.db = db
    
    def get_tiers_by_project(self, project_id: str) -> List[Dict]:
        tiers = self.db.read_csv("reward_tiers.csv")
        return [tier for tier in tiers if tier["project_id"] == project_id]
    
    def get_tier_by_id(self, tier_id: str) -> Optional[Dict]:
        tiers = self.db.read_csv("reward_tiers.csv")
        for tier in tiers:
            if tier["tier_id"] == tier_id:
                return tier
        return None
    
    def update_tier_remaining(self, tier_id: str, decrease_by: int = 1):
        tiers = self.db.read_csv("reward_tiers.csv")
        for tier in tiers:
            if tier["tier_id"] == tier_id:
                tier["remaining"] = str(int(tier["remaining"]) - decrease_by)
                break
        
        fieldnames = ["tier_id", "project_id", "name", "min_amount", "quota", "remaining"]
        self.db.write_csv("reward_tiers.csv", tiers, fieldnames)