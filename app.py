import os
from flask import Flask, render_template, request

base_dir = os.path.dirname(os.path.abspath(__file__))
template_dir = os.path.join(base_dir, 'templates')

app = Flask(__name__, template_folder=template_dir)

@app.route('/')
def index():
    return render_template('login.html')

# PERBAIKAN: Tambahkan route untuk memproses login
@app.route('/login', methods=['POST'])
def login():
    user = request.form['nm'] # Mengambil nama dari input 'nm'
    return f"<h1>Selamat Datang, {user}!</h1><p>Tombol login sekarang sudah berfungsi.</p>"

if __name__ == '__main__':
    app.run(debug=True)