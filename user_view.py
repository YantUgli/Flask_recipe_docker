from flask import Blueprint, request, jsonify
from repository import user, token
from uuid import uuid4

user_blueprint = Blueprint('user', __name__, url_prefix='/user')



@user_blueprint.route('register', methods =['POST'])
def register():
    username = request.json.get('username')
    password = request.json.get('password')

    if not username or not password:
        return jsonify({
            "message" : "username and password required"
        }),400

    if username in user:
        return jsonify({
            "message" : "user already exist"
        }),400

    user[username] = password
    return jsonify({
        "message" : "user created"
    }),201

@user_blueprint.route('login', methods =['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    if not username or not password:
        return jsonify({
            "message" : "username and password required"
        }),400
    
    if user.get(username) != password:
        return jsonify({
            "message" : "invalid username or password"
        }), 400
    
    new_token = str(uuid4())
    token[new_token] = username
    return {
        "message" : "loggin in berhasil" , "token" : new_token
    }