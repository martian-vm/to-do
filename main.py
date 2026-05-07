from flask import Flask, request, render_template_string

app = Flask(__name__)

# In-memory storage for simplicity
todos = []

# HTML template
HTML = """
<!doctype html>
<html>
<head>
    <title>To-Do List</title>
</head>
<body>
    <h1>My To-Do List</h1>
    <form method="POST">
        <input name="task" placeholder="Enter a task" required>
        <button type="submit">Add</button>
    </form>
    <ul>
        {% for task in todos %}
            <li>{{ task }}</li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form.get("task")
        todos.append(task)
    return render_template_string(HTML, todos=todos)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
