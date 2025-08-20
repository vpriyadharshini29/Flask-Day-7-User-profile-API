from flask import Flask, request, render_template
from flask_restful import Api, Resource
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
api = Api(app)

# User Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)

with app.app_context():
    db.create_all()

# API Resource
class UserResource(Resource):
    def get(self, id=None):
        if id:
            user = User.query.get(id)
            if not user:
                return {"message": "User not found"}, 404
            return {"id": user.id, "name": user.name, "email": user.email}
        
        users = User.query.all()
        return [{"id": u.id, "name": u.name, "email": u.email} for u in users]

    def post(self):
        data = request.get_json()
        new_user = User(name=data["name"], email=data["email"])
        db.session.add(new_user)
        db.session.commit()
        return {"message": "User created", "id": new_user.id}, 201

    def put(self, id):
        user = User.query.get(id)
        if not user:
            return {"message": "User not found"}, 404
        data = request.get_json()
        if "name" in data:
            user.name = data["name"]
        if "email" in data:
            user.email = data["email"]
        db.session.commit()
        return {"message": "User updated"}

    def delete(self, id):
        user = User.query.get(id)
        if not user:
            return {"message": "User not found"}, 404
        db.session.delete(user)
        db.session.commit()
        return {"message": "User deleted"}

# API Routes
api.add_resource(UserResource, "/users", "/users/<int:id>")

# UI Route
@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
