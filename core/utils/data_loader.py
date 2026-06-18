import os
import json
import csv
import yaml
from typing import Dict, Any, List
from faker import Faker
from core.utils.logger import log

class DataLoader:
    """
    Utility class for loading and parsing configurations, JSON files, and CSV files.
    """
    
    @staticmethod
    def load_yaml(file_path: str) -> Dict[str, Any]:
        """Loads and parses a YAML file."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"YAML file not found at: {file_path}")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f) or {}
        except Exception as e:
            log.error(f"Failed to read YAML file {file_path}: {e}")
            raise

    @staticmethod
    def load_json(file_path: str) -> Dict[str, Any]:
        """Loads and parses a JSON file."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"JSON file not found at: {file_path}")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            log.error(f"Failed to read JSON file {file_path}: {e}")
            raise

    @staticmethod
    def load_csv(file_path: str) -> List[Dict[str, str]]:
        """Loads and parses a CSV file into a list of dictionaries."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"CSV file not found at: {file_path}")
        results = []
        try:
            with open(file_path, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    results.append(dict(row))
            return results
        except Exception as e:
            log.error(f"Failed to read CSV file {file_path}: {e}")
            raise

class TestDataFactory:
    """
    Factory class to dynamically generate synthetic test data for users, searches, and profiles.
    """
    def __init__(self, locale: str = 'en_US'):
        self.fake = Faker(locale)

    def generate_user_profile(self) -> Dict[str, Any]:
        """Generates dynamic user signup/profile data."""
        first_name = self.fake.first_name()
        last_name = self.fake.last_name()
        return {
            "first_name": first_name,
            "last_name": last_name,
            "email": f"{first_name.lower()}.{last_name.lower()}@{self.fake.free_email_domain()}",
            "password": f"Pass@{self.fake.password(length=10, special_chars=True, digits=True, upper_case=True)}",
            "phone": self.fake.phone_number(),
            "address": self.fake.street_address(),
            "city": self.fake.city(),
            "zipcode": self.fake.zipcode(),
            "bio": self.fake.paragraph(nb_sentences=3),
            "security_question": "What is your pet's name?",
            "security_answer": self.fake.first_name()
        }

    def generate_search_terms(self, count: int = 5) -> List[str]:
        """Generates mock search terms."""
        return [self.fake.word() for _ in range(count)]
