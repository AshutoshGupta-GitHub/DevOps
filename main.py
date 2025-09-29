# from flask import Flask, jsonify, request

# app = Flask(__name__)

# todos = []

# #creat
# @app.route('/', methods['POST'])
# def create_todo():
#     todo = request.get_json()
#     todos.append(todo)
#     return jsonify(todo),201

# #Read All
# @app.route('/', methods['GET'])
# def get_all_todos():
#     return jsonify(todos)

# #Read one
# @app.route('//<int:todo_id>',methods[GET])
# def get_todo(todo_id):
#     for todo in todos:
#         if todo['id'] == todo_id:
#             return jsonify(todo)
#     return ({"error : To Do not found"}),404

# #update
# @app.route('//<int:todo_id>', methods['POST'])
# def update_todo(todo_id):
#     updated_data = request.get_json()
#     for i, todo in enumerate(todos):
#         if todo['id'] == todo_id:
#             todos[i] = updated_data
#             return jsonify(updated_data)
#         return jsonify({'Error':'To Do not Found'}),404
    
# # delete
# @app.route('//<int:todo_id>', methods['DELETE'])
# def delete_todo(todo_id):
#     for i, todo in enumerate(todos):
#         if todo['id'] == todo_id:
#             del todos[i]
#             return jsonify({'message':'Deleted succfully'})
#         return jsonify({'Error':'T Do not Found'}),404
    

# if __name__ == '__main__':
#     app.run(degub=True)

from flask import Flask, jsonify, request

app = Flask(__name__)

todos = []

# Create
@app.route('/', methods=['POST'])
def create_todo():
    todo = request.get_json()
    todos.append(todo)
    return jsonify(todo), 201

# Read All
@app.route('/', methods=['GET'])
def get_all_todos():
    return jsonify(todos)

# Read one
@app.route('/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            return jsonify(todo)
    return jsonify({"error": "To Do not found"}), 404

# Update
@app.route('/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    updated_data = request.get_json()
    for i, todo in enumerate(todos):
        if todo['id'] == todo_id:
            todos[i] = updated_data
            return jsonify(updated_data)
    return jsonify({'error': 'To Do not Found'}), 404
    
# Delete
@app.route('/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    for i, todo in enumerate(todos):
        if todo['id'] == todo_id:
            del todos[i]
            return jsonify({'message': 'Deleted successfully'})
    return jsonify({'error': 'To Do not Found'}), 404
    
if __name__ == '__main__':
    app.run(debug=True)
