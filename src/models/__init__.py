from mongodesu.mongolib import MongoAPI

class DbConnect:
    def __init__(self, uri, database) -> None:
        MongoAPI.connect(uri=uri, database=database)