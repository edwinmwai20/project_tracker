class Task:
    
    def __init__(self, title):
        self.title = title
        self.status = "Pending"


    def to_dict(self):
        return {
            "title": self.title,
            "status": self.status
        }