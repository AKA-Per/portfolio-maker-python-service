from flask import request, Response, json, Blueprint, current_app
from src.services.user_service import getUserByEmail, createUser
import datetime
import traceback


authbp = Blueprint("auth", __name__)

@authbp.route("/signup", methods = ["POST"])
def handle_signup():
    try:
        data = request.json
        if "name" not in data:
            return Response(
                response=json.dumps({"status": "Failed", "error": True, "message": "Name is required"}),
                status=422,
                mimetype="application/json"
            )
        
        if "email" not in data:
            return Response(
                response=json.dumps({"status": "Failed", "error": True, "message": "Email is required"}),
                status=422,
                mimetype="application/json"
            )
        
        if "password" not in data:
            return Response(
                response=json.dumps({"status": "Failed", "error": True, "message": "Password is required"}),
                status=422,
                mimetype="application/json"
            )
        user = getUserByEmail(data["email"])
        if not user:
            bcrypt = current_app.bcrypt
            user_data = { "name": data['name'], "email": data['email'], "password": bcrypt.generate_password_hash(data['password']).decode('utf-8') }
            cuser = createUser(data=user_data)
            payload = {
                        'iat': datetime.datetime.utcnow(),
                        'user_id': str(cuser.inserted_id),
                        'name': user_data['name'],
                        'email': user_data['email'],
            }
        else:
            payload = {
                        'iat': datetime.datetime.utcnow(),
                        'user_id': str(user._id),
                        'name': user.name,
                        'email': user.email,
            }
        
        return Response(response=json.dumps({'status': "success", "error": False, "message": "User Sign In Successful", "token": "sample token", "user": payload}),
                            status=200,
                            mimetype='application/json'
        )
    except Exception as e:
        print(e)
        traceback.print_exc()
        return Response(
                response=json.dumps({'status': "failed", 
                                     "message": "Error Occured",
                                     "error": True,
                                     "error_stack": str(e)}),
                status=500,
                mimetype='application/json'
            )

@authbp.route("/signin", methods = ["POST"])
def handle_signin():
    try:
        print(current_app.secret_key)
        data = request.json
        if "email" and "password" in data:
            user = getUserByEmail(data["email"])
            if user:
                print(user)
                bcrypt = current_app.bcrypt
                if bcrypt.check_password_hash(user.get('password'), data['password']):
                # if data['password'] == user.get('password'):
                    payload = {
                        'iat': datetime.datetime.utcnow(),
                        'user_id': str(user.get("_id")),
                        'name': user.get("name"),
                        'email': user.get("email"),
                    }
                    return Response(
                            response=json.dumps({'status': "success",
                                                 "error": False,
                                                "message": "User Sign In Successful",
                                                "token": "sample token", "user": payload}),
                            status=200,
                            mimetype='application/json'
                        )
                else:
                    return Response(
                        response=json.dumps({"status": "Failed", "error": True, "message": "Password does not match"}),
                        status=400,
                        mimetype="application/json"
                    )
            else:
                return Response(
                        response=json.dumps({"status": "Failed", "error": True, "message": "No User found"}),
                        status=404,
                        mimetype="application/json"
                    )
        else:
            return Response(
                response=json.dumps({"status": "Failed", "error": True, "message": "Field errors"}),
                status=422,
                mimetype="application/json"
            )
        
    except Exception as e:
        print(e)
        traceback.print_exc()
        return Response(
                response=json.dumps({'status': "failed", 
                                     "message": "Error Occured",
                                     "error": True,
                                     "error_stack": str(e)}),
                status=500,
                mimetype='application/json'
            )