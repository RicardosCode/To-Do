from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

#DATA LAYER
db = {1: {"task": "Cook food", "done": False}}
current_id = 1

#HTML
HTML = """
<h1> To-Do List</h1>

<form action="/add" method="POST">
    <input type="text" name="task_text" required>
    <button>Add Task</button>
</form>

<hr>

<ul>
    {% for id, item in db.items() %}
    <li>
        {% if item.done %} <s>{{ item.task }}</s> {% else %} {{ item.task }} {% endif %}

        <form action="/toggle/{{ id }}" method="POST" style="display:inline;">
            <button>Toggle</button>
        </form>

        <form action="/edit/{{ id }}" method="POST" style="display:inline;">
            <input type="text" name="new_text" required>
            <button>Edit</button>
        </form>

        <form action="/delete/{{ id }}" method="POST" style="display:inline;">
            <button>Delete</button>
        </form>
    </li>
    {% endfor %}
</ul>
"""

#LOGIC LAYER
@app.route('/')
def read():
    return render_template_string(HTML, db=db)

@app.route('/add', methods=['POST'])
def add():
    global current_id
    current_id += 1
    db[current_id] = {"task": request.form.get('task_text'), "done": False}
    return redirect('/')

@app.route('/toggle/<int:id>', methods=['POST'])
def toggle(id):
    if id in db:
        db[id]["done"] = not db[id]["done"]
    return redirect('/')

@app.route('/edit/<int:id>', methods=['POST'])
def edit(id):
    if id in db:
        db[id]["task"] = request.form.get('new_text')
    return redirect('/')

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    if id in db:
        del db[id]
    return redirect('/')

# 4. EXECUTION
if __name__ == '__main__':
    app.run(debug=True)