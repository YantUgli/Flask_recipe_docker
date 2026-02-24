from flask import Blueprint, request, jsonify
from repository import recipes, token

recipe_blueprint = Blueprint('recipe', __name__, url_prefix='/recipe')

@recipe_blueprint.before_request
def authenticate():
    _token = request.headers.get('Authorization')
    if not _token:
        return{
            "message": "you must login first"
        }, 400
    
    username = token.get(_token)
    if not username:
        return {
            "message" : "token is invalid"
        }, 400
    
    request.username = username


@recipe_blueprint.route('create', methods=['POST'])
def post_recipe():
    print('here')
    recipe = request.json.get('recipe')
    if not recipe:
        return jsonify({
            "message" : "recipe required"
        }), 400
    
    username = request.username
    recipes.append({
        "username" : username,
        "recipe" : recipe
    })
    return {
        "message" : "recipe created"
    }, 201

@recipe_blueprint.route('list', methods=['GET'])
def get_recipes():
    return recipes, 200