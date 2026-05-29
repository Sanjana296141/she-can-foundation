from flask import Flask, render_template, request, redirect, flash, session
from flask_mysqldb import MySQL
from flask_bcrypt import Bcrypt
from config import *

app = Flask(__name__)

# MySQL Configuration
app.config['MYSQL_HOST'] = MYSQL_HOST
app.config['MYSQL_USER'] = MYSQL_USER
app.config['MYSQL_PASSWORD'] = MYSQL_PASSWORD
app.config['MYSQL_DB'] = MYSQL_DB

# Secret Key
app.secret_key = SECRET_KEY

# Initialize MySQL and Bcrypt
mysql = MySQL(app)
bcrypt = Bcrypt(app)


# =========================
# HOME PAGE
# =========================
@app.route('/')
def home():

    cur = mysql.connection.cursor()

    cur.execute("SELECT COUNT(*) FROM volunteers")

    volunteer_count = cur.fetchone()[0]

    cur.close()

    return render_template(
        'index.html',
        volunteer_count=volunteer_count
    )

# =========================
# ABOUT PAGE
# =========================
@app.route('/about')
def about():
    return render_template('about.html')



# =========================
# PROGRAMS PAGE
# =========================
@app.route('/programs')
def programs():
    return render_template('programs.html')


# =========================
# donate PAGE
# =========================
@app.route('/donate')
def donate():
    return render_template('donate.html')

# =========================
# GET INVOLVED PAGE
# =========================
@app.route('/get-involved', methods=['GET', 'POST'])
def get_involved():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        interest = request.form['interest']

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO volunteers(name, email, interest) VALUES(%s,%s,%s)",
            (name, email, interest)
        )

        mysql.connection.commit()
        cur.close()

        flash('Registration successful!', 'success')

        return redirect('/volunteer-info')

    return render_template('get_involved.html')


# =========================
# VOLUNTEER INFO PAGE
# =========================
@app.route('/volunteer-info')
def volunteer_info():

    return render_template('volunteer_info.html')

# =========================
# NEWSLETTER
# =========================
@app.route('/newsletter', methods=['POST'])
def newsletter():

    email = request.form['email']

    cur = mysql.connection.cursor()

    cur.execute(
        "INSERT INTO newsletter(email) VALUES(%s)",
        [email]
    )

    mysql.connection.commit()
    cur.close()

    flash('Newsletter subscription successful!', 'success')

    return redirect('/')


# =========================
# REGISTER
# =========================
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        # Hash Password
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO users(name, email, password) VALUES(%s,%s,%s)",
            (name, email, hashed_password)
        )

        mysql.connection.commit()
        cur.close()

        flash('Registration successful!', 'success')

        return redirect('/login')

    return render_template('register.html')


# =========================
# LOGIN
# =========================
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s",
            [email]
        )

        user = cur.fetchone()

        cur.close()

        if user:

            if bcrypt.check_password_hash(user[3], password):

                session['user'] = user[1]

                flash('Login successful!', 'success')

                return redirect('/dashboard')

            else:
                flash('Incorrect password', 'danger')

        else:
            flash('User not found', 'danger')

    return render_template('login.html')


# =========================
# DASHBOARD
# =========================
@app.route('/dashboard')
def dashboard():

    if 'user' in session:
        return render_template('dashboard.html')

    flash('Please login first', 'warning')

    return redirect('/login')


# =========================
# LOGOUT
# =========================
@app.route('/logout')
def logout():

    session.pop('user', None)

    flash('Logged out successfully', 'success')

    return redirect('/')


# =========================
# RUN APP
# =========================
if __name__ == '__main__':
    app.run(debug=True)