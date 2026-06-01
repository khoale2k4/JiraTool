"""
Service layer for Jira Integration.
The actual HTTP requests and logic will be implemented by the developer.
This class defines the interface required by the Views.
"""

class JiraClient:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
    
    def get_issues(self, jql: str) -> list:
        # Return mock data with some worklogs to test the totals logic
        return [
            {
                "key": "MOCK-1",
                "summary": "Implement Login Logic",
                "worklogs": [
                    {"date": 2, "time_spent_seconds": 7200},   # 2h
                    {"date": 3, "time_spent_seconds": 18000},  # 5h
                ]
            },
            {
                "key": "MOCK-2",
                "summary": "Fix styling issues",
                "worklogs": [
                    {"date": 3, "time_spent_seconds": 3600},   # 1h
                    {"date": 10, "time_spent_seconds": 14400}, # 4h
                ]
            }
        ]

    def add_worklog(self, issue_id: str, time_spent: str, comment: str) -> bool:
        return True
