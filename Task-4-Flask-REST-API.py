from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory data storage
users = {}

# GET - Retrieve all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# GET - Retrieve a single user by ID
@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"message": "User not found"}), 404

# POST - Add a new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    user_id = str(len(users) + 1)
    users[user_id] = {
        "name": data.get("name"),
        "email": data.get("email")
    }
    return jsonify({"message": "User added", "id": user_id}), 201

# PUT - Update existing user
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    if user_id in users:
        users[user_id].update({
            "name": data.get("name", users[user_id]["name"]),
            "email": data.get("email", users[user_id]["email"])
        })
        return jsonify({"message": "User updated"}), 200
    return jsonify({"message": "User not found"}), 404

# DELETE - Remove user
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]
        return jsonify({"message": "User deleted"}), 200
    return jsonify({"message": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
```

