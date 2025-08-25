from flask import Flask, render_template, request, jsonify
import io
import sys

import osint  # replace with your actual filename without .py

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')

# Helper to capture print output from your functions
def capture_output(func, *args):
    buffer = io.StringIO()
    sys_stdout = sys.stdout
    sys.stdout = buffer
    try:
        func(*args)
    finally:
        sys.stdout = sys_stdout
    return buffer.getvalue()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/run', methods=['POST'])
def run():
    choice = request.form.get('choice')
    if choice == '1':
        full_name = request.form.get('full_name', '').strip()
        output = capture_output(osint.check_full_name, full_name)
    elif choice == '2':
        username = request.form.get('username', '').strip()
        output = capture_output(osint.check_social, username)
    elif choice == '3':
        phone = request.form.get('phone', '').strip()
        country = request.form.get('country', '').strip()
        api_key = request.form.get('api_key', '').strip()
        output = capture_output(osint.check_phone, phone, country, api_key)
    elif choice == '4':
        ip = request.form.get('ip', '').strip()
        output = capture_output(osint.check_geoip, ip)
    else:
        output = "Invalid choice"
    return jsonify({"result": output})

if __name__ == '__main__':
    app.run(debug=True)
