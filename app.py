from flask import Flask
from flasgger import Swagger
from user_view import user_blueprint
from recipe_view import recipe_blueprint

app = Flask(__name__)
swagger = Swagger(app=app)


# POST /user/login
# POST /user/register
app.register_blueprint(user_blueprint)

app.register_blueprint(recipe_blueprint)



if __name__ == "__main__":
    app.run(debug=True)