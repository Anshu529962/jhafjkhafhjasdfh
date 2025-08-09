from flask import Flask, request, render_template_string
import os
import sqlite3

# Import inside a function to prevent circular import
def get_discovered_databases():
    from dynamic_db_handler import dynamic_db_handler
    return dynamic_db_handler.discovered_databases

app = Flask(__name__)

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>DB Path Debugger</title>
    <style>
        body { font-family: Arial, sans-serif; margin:20px; background:#f4f7fa; }
        .box { background:white; padding:20px; border-radius:8px; max-width:800px; margin:auto; box-shadow:0 2px 10px rgba(0,0,0,0.1); }
        .ok { color:green; font-weight:bold; }
        .bad { color:red; font-weight:bold; }
        code { background:#eee; padding:2px 6px; border-radius:4px; }
    </style>
</head>
<body>
<div class="box">
    <h1>🛠 Database Path Debugger</h1>
    <form method="post">
        <label><b>Select discovered DB:</b></label>
        <select name="db_file">
            {% for cat, dbs in discovered.items() %}
            <optgroup label="{{ cat }}">
                {% for db in dbs %}
                <option value="{{ db.file }}" {% if selected==db.file %}selected{% endif %}>{{ db.file }}</option>
                {% endfor %}
            </optgroup>
            {% endfor %}
        </select>
        <button type="submit">Check</button>
    </form>
    <br>
    <form method="post">
        <label><b>Or enter custom DB path:</b></label>
        <input name="db_file" value="{{ selected }}" style="width:350px">
        <button type="submit">Check</button>
    </form>

    {% if checked %}
    <hr>
    <p><b>Raw Input:</b> <code>{{ raw }}</code></p>
    <p><b>Path Type:</b> {% if is_abs %}<span class="ok">ABSOLUTE</span>{% else %}<span class="bad">RELATIVE</span>{% endif %}</p>
    <p><b>Normalized Path:</b> <code>{{ norm }}</code></p>
    <p><b>File Exists:</b> {% if exists %}<span class="ok">YES</span>{% else %}<span class="bad">NO</span>{% endif %}</p>
    <p><b>SQLite Connection:</b> {% if can_conn %}<span class="ok">SUCCESS</span>{% else %}<span class="bad">FAILED</span>{% endif %}</p>
    {% if tables %}
    <p><b>Tables:</b> {% for t in tables %}<code>{{ t }}</code> {% endfor %}</p>
    {% endif %}
    {% if error %}
    <p class="bad"><b>Error:</b> {{ error }}</p>
    {% endif %}
    {% endif %}
</div>
</body>
</html>
"""

BASE_DIR = "/var/data"

def normalize(path):
    return path if os.path.isabs(path) else os.path.join(BASE_DIR, os.path.basename(path))

@app.route("/", methods=["GET", "POST"])
def home():
    selected = ""
    raw = ""
    norm = ""
    is_abs = False
    exists = False
    can_conn = False
    tables = []
    error = ""
    checked = False

    discovered = get_discovered_databases()

    if request.method == "POST":
        selected = request.form.get("db_file", "").strip()
        raw = selected
        is_abs = os.path.isabs(selected)
        norm = normalize(selected)
        exists = os.path.exists(norm)
        if exists:
            try:
                conn = sqlite3.connect(norm)
                cur = conn.cursor()
                cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
                tables = [row[0] for row in cur.fetchall()]
                conn.close()
                can_conn = True
            except Exception as e:
                error = str(e)
        checked = True

    return render_template_string(TEMPLATE,
                                  discovered=discovered,
                                  selected=selected,
                                  raw=raw,
                                  norm=norm,
                                  is_abs=is_abs,
                                  exists=exists,
                                  can_conn=can_conn,
                                  tables=tables,
                                  error=error,
                                  checked=checked)

if __name__ == "__main__":
    app.run(port=5055, debug=True)
