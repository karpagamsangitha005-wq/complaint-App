from flask import Flask, render_template_string, request, redirect
import sqlite3
from datetime import datetime
app = Flask(__name__)

def get_db():
    return sqlite3.connect('smart_government.db')

HTML = """
<h1 style='background:#0a3d62;color:white;padding:20px;text-align:center'>SMART GOVERNMENT GRIEVANCE - TN GOVT</h1>
<div style='background:white;margin:15px;padding:20px;border-radius:10px;'>
<h2>Register Complaint</h2>
<form method="POST" action="/add">
<input name="name" placeholder="Name" required style='width:100%;padding:10px;margin:5px 0'><br>
<input name="mobile" placeholder="Mobile" required style='width:100%;padding:10px;margin:5px 0'><br>
<input name="location" placeholder="Location" required style='width:100%;padding:10px;margin:5px 0'><br>
<select name="category" style='width:100%;padding:10px'><option>Water Supply</option><option>Road Damage</option><option>Street Light</option><option>Garbage</option></select><br><br>
<textarea name="desc" placeholder="Complaint" required style='width:100%;padding:10px'></textarea><br><br>
<button style='background:#0a3d62;color:white;padding:12px;width:100%'>Submit</button>
</form>
</div>
<div style='background:white;margin:15px;padding:20px;border-radius:10px;'>
<h2>Complaints: {{total}}</h2>
{% for c in complaints %}<p><b>{{c[0]}} - {{c[1]}}</b> - {{c[5]}} - {{c[7]}}</p>{% endfor %}
</div>
"""

@app.route('/')
def home():
    conn=get_db();cur=conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS complaints (id INTEGER PRIMARY KEY, name TEXT, mobile TEXT, category TEXT, dept TEXT, location TEXT, status TEXT, description TEXT, date TEXT)')
    cur.execute('SELECT * FROM complaints ORDER BY id DESC');data=cur.fetchall();conn.close()
    return render_template_string(HTML, complaints=data, total=len(data))

@app.route('/add', methods=['POST'])
def add():
    conn=get_db();cur=conn.cursor()
    cur.execute('INSERT INTO complaints (name,mobile,category,dept,location,status,description,date) VALUES (?,?,?,?,?,?,?,?)',(request.form['name'],request.form['mobile'],request.form['category'],'General',request.form['location'],'Pending',request.form['desc'],datetime.now().strftime("%d-%m-%Y")))
    conn.commit();conn.close();return redirect('/')

if __name__ == '__main__':
    print("WEBSITE STARTED - Open http://127.0.0.1:5000")
    app.run(debug=True)