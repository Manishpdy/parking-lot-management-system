# Flask ke required modules
from flask import Flask, render_template, request, redirect, flash

# Password hashing ke liye
from werkzeug.security import generate_password_hash, check_password_hash

# Database connection aur cursor
from DB import db, cursor


# Flask application create
app = Flask(__name__)

# Flash messages ke liye secret key
app.secret_key = "parking_lot_secret_key"


# ==================================================
# LOGIN PAGE
# ==================================================
@app.route('/', methods=['GET'])
def login():
    return render_template('Login.html')
# ==================================================
# LOGIN PROCESS
# URL: /Login
#
# POST request:
# Username aur Password database se check karega
# ==================================================
@app.route('/Login', methods=['POST'])
def login_process():
    # ----------------------------------------------
    # FORM SE USERNAME AUR PASSWORD LENA
    # ----------------------------------------------
    username = request.form['username'].strip()
    password = request.form['password']
    # ----------------------------------------------
    # DATABASE ME USERNAME SEARCH KARNA
    # ----------------------------------------------
    query = """
        SELECT user_id, full_name, username, password
        FROM users
        WHERE username = %s
    """
    cursor.execute(query, (username,))
    # Database se user ka record lena
    user = cursor.fetchone()
    # ----------------------------------------------
    # USERNAME CHECK
    # ----------------------------------------------
    if user is None:
        flash("Invalid username or password.", "error")
        return redirect('/')
    # ----------------------------------------------
    # DATABASE SE HASHED PASSWORD LENA
    #
    # user[0]  = user_id
    # user[1]  = full_name
    # user[2]  = username
    # user[3]  = password
    # ----------------------------------------------
    stored_password = user[3]
    # ----------------------------------------------
    # PASSWORD CHECK
    # ----------------------------------------------
    if not check_password_hash(stored_password, password):
        flash("Invalid username or password.", "error")
        return redirect('/')
    # ----------------------------------------------
    # LOGIN SUCCESS
    # ----------------------------------------------
    flash("Login successful.", "success")
    return redirect('/Dashboard')


# ==================================================
# REGISTER PAGE
# GET  -> Register page show
# POST -> User registration process
# ==================================================
@app.route('/Register', methods=['GET', 'POST'])
def register():

    # Agar form submit hua hai
    if request.method == 'POST':

        # Form se data lena
        full_name = request.form['full_name'].strip()
        email = request.form['email'].strip()
        username = request.form['username'].strip()
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        # ==========================================
        # TERMS & CONDITIONS CHECK
        # ==========================================

        terms = request.form.get('terms')

        if terms != 'accepted':
            flash("Please accept the Terms & Conditions.", "error")
            return redirect('/Register')


        # ==========================================
        # PASSWORD MATCH CHECK
        # ==========================================

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect('/Register')


        # ==========================================
        # USERNAME ALREADY EXISTS CHECK
        # ==========================================

        cursor.execute(
            "SELECT user_id FROM users WHERE username = %s",
            (username,)
        )

        existing_username = cursor.fetchone()

        if existing_username:
            flash("Username already exists. Please choose another username.", "error")
            return redirect('/Register')


        # ==========================================
        # EMAIL ALREADY EXISTS CHECK
        # ==========================================

        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )

        existing_email = cursor.fetchone()

        if existing_email:
            flash("Email already registered. Please use another email.", "error")
            return redirect('/Register')


        # ==========================================
        # PASSWORD HASH
        # ==========================================

        hashed_password = generate_password_hash(password)


        # ==========================================
        # INSERT USER INTO DATABASE
        # ==========================================

        query = """
            INSERT INTO users
            (full_name, email, username, password)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            full_name,
            email,
            username,
            hashed_password
        )


        cursor.execute(query, values)

        # Changes permanently save
        db.commit()


        # ==========================================
        # SUCCESS MESSAGE
        # ==========================================

        flash("Account created successfully. Please login.", "success")

        return redirect('/')


    # GET request
    return render_template('Register.html')


# ==================================================
# DASHBOARD PAGE
# ==================================================
@app.route('/Dashboard')
def dashboard():
    return render_template('Dashboard.html')


# ==================================================
# VEHICLE ENTRY PAGE
# ==================================================
@app.route('/Vehicle_entry')
def vehicle_entry():
    return render_template('Vehicle_entry.html')


# ==================================================
# VEHICLE EXIT PAGE
# ==================================================
@app.route('/Vehicle_exit')
def vehicle_exit():
    return render_template('Vehicle_exit.html')


# ==================================================
# PARKING STATUS PAGE
# ==================================================
@app.route('/Parking_status')
def parking_status():
    return render_template('Parking_status.html')


# ==================================================
# VEHICLE HISTORY PAGE
# ==================================================
@app.route('/Vehicle_history')
def history():
    return render_template('Vehicle_history.html')


# ==================================================
# WAITING QUEUE PAGE
# ==================================================
@app.route('/Waiting_queue')
def queue():
    return render_template('Waiting_queue.html')


# ==================================================
# APPLICATION START
# ==================================================
if __name__ == '__main__':
    app.run(debug=True)