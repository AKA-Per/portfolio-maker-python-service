from mongodesu.mongolib import Model, StringField, NumberField

class User(Model):
    name = StringField(size=50, required=True, default="N/A")
    email = StringField(size=150, required=True)
    # age = NumberField(required=True, default=0)
    password = StringField(size=500, required=True)