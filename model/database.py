import csv
import os
from datetime import datetime
from typing import List, Dict, Any, Optional

class Database:
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.ensure_data_directory()
        self.initialize_sample_data()
    
    def ensure_data_directory(self):
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def read_csv(self, filename: str) -> List[Dict[str, str]]:
        filepath = os.path.join(self.data_dir, filename)
        if not os.path.exists(filepath):
            return []
        
        with open(filepath, 'r', encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file)
            return list(reader)
    
    def write_csv(self, filename: str, data: List[Dict[str, Any]], fieldnames: List[str]):
        filepath = os.path.join(self.data_dir, filename)
        with open(filepath, 'w', encoding='utf-8', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    
    def append_csv(self, filename: str, data: Dict[str, Any], fieldnames: List[str]):
        filepath = os.path.join(self.data_dir, filename)
        file_exists = os.path.exists(filepath)
        
        with open(filepath, 'a', encoding='utf-8', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(data)
    
    def initialize_sample_data(self):
        if os.path.exists(os.path.join(self.data_dir, "projects.csv")):
            return
        
        #  Users
        users = [
            {"user_id": "1", "username": "john_doe", "email": "john@email.com", "password": "password123"},
            {"user_id": "2", "username": "jane_smith", "email": "jane@email.com", "password": "password123"},
            {"user_id": "3", "username": "bob_wilson", "email": "bob@email.com", "password": "password123"},
            {"user_id": "4", "username": "alice_brown", "email": "alice@email.com", "password": "password123"},
            {"user_id": "5", "username": "charlie_davis", "email": "charlie@email.com", "password": "password123"},
            {"user_id": "6", "username": "diana_miller", "email": "diana@email.com", "password": "password123"},
            {"user_id": "7", "username": "frank_garcia", "email": "frank@email.com", "password": "password123"},
            {"user_id": "8", "username": "grace_taylor", "email": "grace@email.com", "password": "password123"},
            {"user_id": "9", "username": "henry_clark", "email": "henry@email.com", "password": "password123"},
            {"user_id": "10", "username": "ivy_white", "email": "ivy@email.com", "password": "password123"},
        ]
        self.write_csv("users.csv", users, ["user_id", "username", "email", "password"])
        
        # Projects
        projects = [
    {"project_id": "12345678", "name": "Smart Home IoT Kit", "goal": "50000",
     "deadline": "2025-12-31", "current_amount": "15000", "category": "Technology", "created_at": "2025-01-01"},
    {"project_id": "23456789", "name": "Eco-Friendly Water Bottle", "goal": "25000",
     "deadline": "2025-11-15", "current_amount": "8500", "category": "Environment", "created_at": "2025-01-02"},
    {"project_id": "34567890", "name": "Educational Board Game", "goal": "15000",
     "deadline": "2025-10-20", "current_amount": "12000", "category": "Education", "created_at": "2025-01-03"},
    {"project_id": "45678901", "name": "Artisan Coffee Roastery", "goal": "75000",
     "deadline": "2026-01-30", "current_amount": "22000", "category": "Food", "created_at": "2025-01-04"},
    {"project_id": "56789012", "name": "Mobile App for Meditation", "goal": "30000",
     "deadline": "2025-12-10", "current_amount": "18500", "category": "Health", "created_at": "2025-01-05"},
    {"project_id": "67890123", "name": "Sustainable Fashion Line", "goal": "40000",
     "deadline": "2025-11-25", "current_amount": "35000", "category": "Fashion", "created_at": "2025-01-06"},
    {"project_id": "78901234", "name": "Community Garden Project", "goal": "20000",
     "deadline": "2025-10-15", "current_amount": "5500", "category": "Environment", "created_at": "2025-01-07"},
    {"project_id": "89012345", "name": "VR Learning Platform", "goal": "100000",
     "deadline": "2026-02-28", "current_amount": "45000", "category": "Technology", "created_at": "2025-01-08"},]
        self.write_csv("projects.csv", projects, ["project_id", "name", "goal", "deadline", "current_amount", "category","created_at"])

        # Reward Tiers
        reward_tiers = [
            {"tier_id": "1", "project_id": "12345678", "name": "Early Bird Kit", "min_amount": "500", "quota": "50", "remaining": "30"},
            {"tier_id": "2", "project_id": "12345678", "name": "Complete Kit", "min_amount": "1000", "quota": "30", "remaining": "25"},
            {"tier_id": "3", "project_id": "12345678", "name": "Premium Package", "min_amount": "2000", "quota": "10", "remaining": "8"},
            {"tier_id": "4", "project_id": "23456789", "name": "Single Bottle", "min_amount": "250", "quota": "100", "remaining": "75"},
            {"tier_id": "5", "project_id": "23456789", "name": "Family Pack", "min_amount": "800", "quota": "50", "remaining": "40"},
            {"tier_id": "6", "project_id": "34567890", "name": "Standard Game", "min_amount": "300", "quota": "200", "remaining": "160"},
            {"tier_id": "7", "project_id": "34567890", "name": "Deluxe Edition", "min_amount": "600", "quota": "100", "remaining": "85"},
            {"tier_id": "8", "project_id": "45678901", "name": "Coffee Lover", "min_amount": "150", "quota": "500", "remaining": "350"},
            {"tier_id": "9", "project_id": "45678901", "name": "Roaster's Choice", "min_amount": "400", "quota": "200", "remaining": "180"},
        ]
        self.write_csv("reward_tiers.csv", reward_tiers, ["tier_id", "project_id", "name", "min_amount", "quota", "remaining"])
        
        # Pledges 
        pledges = [
            {"pledge_id": "1", "user_id": "1", "project_id": "12345678", "amount": "1000", "tier_id": "2", "timestamp": "2025-09-15 10:30:00", "status": "SUCCESS"},
            {"pledge_id": "2", "user_id": "2", "project_id": "23456789", "amount": "300", "tier_id": "4", "timestamp": "2025-09-16 14:20:00", "status": "SUCCESS"},
            {"pledge_id": "3", "user_id": "3", "project_id": "12345678", "amount": "200", "tier_id": "1", "timestamp": "2025-09-17 09:15:00", "status": "REJECTED"},
            {"pledge_id": "4", "user_id": "4", "project_id": "34567890", "amount": "600", "tier_id": "7", "timestamp": "2025-09-18 16:45:00", "status": "SUCCESS"},
            {"pledge_id": "5", "user_id": "5", "project_id": "45678901", "amount": "100", "tier_id": "8", "timestamp": "2025-09-19 11:30:00", "status": "REJECTED"},
            {"pledge_id": "6", "user_id": "6", "project_id": "23456789", "amount": "800", "tier_id": "5", "timestamp": "2025-09-20 13:00:00", "status": "SUCCESS"},
        ]
        self.write_csv("pledges.csv", pledges, ["pledge_id", "user_id", "project_id", "amount", "tier_id", "timestamp", "status"])