from flask import Flask
import os
from src.config.config import Config
from dotenv import load_dotenv
from src.models import DbConnect
from flask_bcrypt import Bcrypt
import logging
logging.getLogger('pymongo').setLevel(logging.DEBUG)
# Load the environment data
load_dotenv()

# Create the flask app
app = Flask(__name__)

# Call the dev config
config = Config().dev_config

# mark the env of the app based on the config
app.env = config.ENV

app.secret_key = os.environ.get("SECRET_KEY")
bcrypt = Bcrypt(app)
app.bcrypt = bcrypt
# Initailize the db
db = DbConnect(uri=os.environ.get("MONGODB_HOST_URI"), database=os.environ.get("MONGODB_DATABASE"))

## Initialize the routes
from src.routes import api

app.register_blueprint(api, url_prefix="/api")
