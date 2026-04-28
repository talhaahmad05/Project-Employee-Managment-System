class User:
    def __init__(self, id, username, role, password_hash=None):
        self.id = id
        self.username = username
        self.role = role
        self.password_hash = password_hash
        
    @classmethod
    def from_db_row(cls, row):
        if not row:
            return None
        return cls(
            id=row[0],
            username=row[1],
            password_hash=row[2],
            role=row[3]
        )
