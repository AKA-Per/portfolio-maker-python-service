from src.models.user_model import User

def getUserByEmail(email: str):
    user = User()
    return user.find_one({"email": email})

def createUser(data):
    user = User()
    user.name = data['name']
    user.email = data['email']
    user.password = data['password']
    return user.save()
