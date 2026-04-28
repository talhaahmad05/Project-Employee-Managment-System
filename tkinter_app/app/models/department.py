class Department:
    def __init__(self, id, name, description=None):
        self.id = id
        self.name = name
        self.description = description
        
    @classmethod
    def from_db_row(cls, row):
        if not row:
            return None
        return cls(
            id=row[0],
            name=row[1],
            description=row[2]
        )
