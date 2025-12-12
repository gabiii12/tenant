from flask import Flask, render_template, request, redirect, url_for, flash, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "123"

def get_db_connection():
    return mysql.connector.connect(
        user='root',
        host='localhost',
        password='',
        database='tenant_management'
    )

@app.route('/')
def index():
    return render_template('log_in.html')

@app.route('/login', methods=['POST'])
def log_in():
    username = request.form['username']
    password = request.form['password']

    if username == "admin" and password == "admin":
        session['room_number'] = "admin"
        session['tenant_name'] = "Administrator"
        return redirect(url_for('admin'))

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT room_number, tenant_name, password FROM tenants WHERE room_number = %s", (username,))
    row = cursor.fetchone()
    cursor.close()
    db.close()

    if row is None:
        flash("Account not found")
        return redirect(url_for('index'))

    if password != row['password']:
        flash("Invalid password")
        return redirect(url_for('index'))

    session['room_number'] = row['room_number']
    session['tenant_name'] = row['tenant_name']
    return redirect(url_for('tenant_dashboard'))

@app.route('/admin')
def admin():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tenants")
    tenants = cursor.fetchall()
    cursor.execute("SELECT COUNT(*) as total FROM tenants")
    count = cursor.fetchone()['total']
    cursor.execute("SELECT COUNT(*) as paid FROM tenants WHERE status='PAID'")
    paid = cursor.fetchone()['paid']
    cursor.execute("SELECT COUNT(*) as unpaid FROM tenants WHERE status='UNPAID'")
    unpaid = cursor.fetchone()['unpaid']
    cursor.close()
    db.close()
    return render_template('admin_dash.html', tenants=tenants, count=count, paid=paid, unpaid=unpaid)

@app.route('/tenant')
def tenant():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tenants")
    tenants = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('tenant.html', tenants=tenants)

@app.route('/remove_tenant', methods=['POST'])
def remove_tenant():
    room = request.form['room_number']
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM tenants WHERE room_number = %s", (room,))
    db.commit()
    cursor.close()
    db.close()
    flash("Tenant removed successfully!")
    return redirect(url_for('tenant'))

@app.route('/addten')
def addten():
    return render_template('add_tenant.html')

@app.route('/add_tenant_page', methods=['POST'])
def add_tenant_page():
    rm = request.form['room_number']
    tm = request.form['tenant_name']
    pss = request.form['password']
    bl = request.form['balance']
    st = request.form['status']

    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO tenants (room_number, tenant_name, password, balance, status) VALUES (%s, %s, %s, %s, %s)",
        (rm, tm, pss, bl, st)
    )
    db.commit()
    cursor.close()
    db.close()
    flash("Tenant added successfully!")
    return redirect(url_for('admin'))

@app.route('/edit_tenant/<room_number>', methods=['GET'])
def edit_tenant(room_number):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tenants WHERE room_number = %s", (room_number,))
    tenant = cursor.fetchone()
    cursor.close()
    db.close()

    if not tenant:
        flash("Tenant not found")
        return redirect(url_for('tenant'))

    return render_template('edit_tenant.html', tenant=tenant)

@app.route('/update_tenant/<room_number>', methods=['POST'])
def update_tenant(room_number):
    tenant_name = request.form['tenant_name']
    balance = request.form['balance']
    status = request.form['status']

    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE tenants SET tenant_name=%s, balance=%s, status=%s WHERE room_number=%s",
        (tenant_name, balance, status, room_number)
    )
    db.commit()
    cursor.close()
    db.close()
    flash("Tenant updated successfully!")
    return redirect(url_for('tenant'))

@app.route('/complaints')
def complaints():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM complaints ORDER BY created_at DESC")
    complaints = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('complaints.html', complaints=complaints)

@app.route('/update_complaint/<int:complaint_id>', methods=['POST'])
def update_complaint(complaint_id):
    new_status = request.form['status']
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("UPDATE complaints SET status=%s WHERE id=%s", (new_status, complaint_id))
    db.commit()
    cursor.close()
    db.close()
    flash("Complaint updated successfully!")
    return redirect(url_for('complaints'))

@app.route('/tenant_dashboard')
def tenant_dashboard():
    room_number = session.get('room_number')
    if not room_number:
        flash("Please log in first.")
        return redirect(url_for('index'))

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tenants WHERE room_number=%s", (room_number,))
    tenant = cursor.fetchone()
    cursor.execute("SELECT * FROM complaints WHERE room_number=%s ORDER BY created_at DESC", (room_number,))
    complaints = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('tenant_dashboard.html', tenant=tenant, complaints=complaints)

@app.route('/add_complaint', methods=['POST'])
def add_complaint():
    room_number = session.get('room_number')
    complaint_text = request.form['complaint']
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO complaints (room_number, tenant_name, complaint) VALUES (%s, %s, %s)",
        (room_number, session.get('tenant_name'), complaint_text)
    )
    db.commit()
    cursor.close()
    db.close()
    flash("Complaint submitted successfully!")
    return redirect(url_for('tenant_dashboard'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
