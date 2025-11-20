Cybersecurity Awareness App for Teenagers (Flask)
------------------------------------------------
Files:
- app.py                (main Flask application)
- cyber_questions.json  (quiz questions)
- templates/            (HTML templates)
- static/style.css      (basic styles)
- cyber.db              (SQLite database will be created at first run)

How to run:
1. (Optional) create a virtualenv:
   python -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows
2. Install Flask:
   pip install flask
3. Run the app:
   python app.py
4. Open http://127.0.0.1:5000 in your browser.

Notes:
- This is a starter project. Passwords are stored in plaintext for simplicity.
  For production, use hashed passwords (werkzeug.security) and proper auth.
- To change the secret key, set the environment variable CYBER_SECRET_KEY.
