class ProductionConfig:
    def __init__(self) -> None:
        self.ENV = "production"
        self.DEBUG = False
        self.PORT = 80 # For now 80, this will be defined in the env file
        self.HOST = '0.0.0.0'
    
