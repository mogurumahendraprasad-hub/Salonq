from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('saloon.html')


@app.route('/book', methods=['POST'])
def book():

    name = request.form['name']
    phone = request.form['phone']
    service = request.form['service']
    date = request.form['date']
    time = request.form['time']

    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="18202527",
        database="salonq"
    )

    cursor = db.cursor()

    sql = """
    INSERT INTO bookings
    (name, phone, service, booking_date, booking_time)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, phone, service, date, time)

    cursor.execute(sql, values)
    db.commit()

    cursor.close()
    db.close()

    return f"""
<!DOCTYPE html>
<html>
<head>
<title>Booking Confirmed</title>

<style>

body {{
    margin:0;
    font-family:Arial,sans-serif;
    background:linear-gradient(135deg,#667eea,#764ba2);
    display:flex;
    justify-content:center;
    align-items:center;
    min-height:100vh;
}}

.card {{
    background:white;
    width:500px;
    padding:40px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 20px 40px rgba(0,0,0,0.2);
}}

.tick {{
    width:100px;
    height:100px;
    background:#22c55e;
    border-radius:50%;
    margin:auto;
    display:flex;
    justify-content:center;
    align-items:center;
    color:white;
    font-size:55px;
}}

h1 {{
    color:#22c55e;
}}

.subtitle {{
    color:#666;
}}

.details {{
    background:#f8fafc;
    padding:20px;
    border-radius:12px;
    text-align:left;
    margin-top:20px;
    line-height:2;
}}

.btn {{
    display:inline-block;
    margin-top:20px;
    padding:12px 25px;
    background:#2563eb;
    color:white;
    text-decoration:none;
    border-radius:8px;
}}

</style>
</head>

<body>

<div class="card">

<div class="tick">✓</div>

<h1>Booking Confirmed!</h1>

<p class="subtitle">
Your appointment has been booked successfully.
</p>

<div class="details">
<b>Name:</b> {name}<br>
<b>Phone:</b> {phone}<br>
<b>Service:</b> {service}<br>
<b>Date:</b> {date}<br>
<b>Time:</b> {time}<br>
</div>

<a href="/" class="btn">Book Another Appointment</a>

</div>

</body>
</html>
"""

if __name__ == '__main__':
    app.run(debug=True)