from flask import Flask, jsonify, request, render_template, abort

app = Flask(__name__)

tasks = []
current_id = 1

def get_task(task_id):
    return next((t for t in tasks if t["id"] == task_id), None)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tasks', methods=['POST'])
def create_task():
    global current_id
    data = request.get_json()
    if not data or "title" not in data or "due_date" not in data:
        return jsonify({"error": "title and due_date required"}), 400
    task = {
        "id": current_id,
        "title": data["title"],
        "due_date": data["due_date"],
        "done": False
    }
    tasks.append(task)
    current_id += 1
    return jsonify(task), 201

@app.route('/tasks', methods=['GET'])
def list_tasks():
    return jsonify(tasks)

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task_endpoint(task_id):
    task = get_task(task_id)
    if not task:
        abort(404)
    return jsonify(task)

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = get_task(task_id)
    if not task:
        abort(404)
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    title = data.get("title", task["title"])
    due_date = data.get("due_date", task["due_date"])
    done = data.get("done", task["done"])
    task.update({"title": title, "due_date": due_date, "done": done})
    return jsonify(task)

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = get_task(task_id)
    if not task:
        abort(404)
    tasks.remove(task)
    return jsonify({"message": "Task deleted"})

if __name__ == '__main__':
    app.run(debug=True)
