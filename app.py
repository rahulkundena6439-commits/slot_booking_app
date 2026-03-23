from flask import Flask, render_template, request, redirect, flash
import mysql.connector
from config import DB_CONFIG
from datetime import date, datetime

app = Flask(__name__)
app.secret_key = "secret123"

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

# Auto create today's slots
def insert_today_slots():
    conn = get_db_connection()
    cursor = conn.cursor()

    today = date.today()

    cursor.execute("SELECT COUNT(*) FROM slots WHERE slot_date=%s", (today,))
    count = cursor.fetchone()[0]

    if count == 0:
        slots = [
            "10:00 AM - 11:00 AM",
            "11:00 AM - 12:00 PM",
            "12:00 PM - 01:00 PM",
            "02:00 PM - 03:00 PM",
            "03:00 PM - 04:00 PM"
        ]

        for s in slots:
            cursor.execute(
                "INSERT INTO slots (slot_time, slot_date) VALUES (%s, %s)",
                (s, today)
            )

        conn.commit()

    conn.close()

@app.route('/')
def index():
    insert_today_slots()

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    today = date.today()

    cursor.execute("SELECT * FROM slots WHERE slot_date=%s", (today,))
    slots = cursor.fetchall()

    current_time = datetime.now().strftime("%H:%M")

    for slot in slots:
        slot_time = slot['slot_time'].split('-')[0].strip()
        slot_time_obj = datetime.strptime(slot_time, "%I:%M %p").strftime("%H:%M")

        slot['is_disabled'] = False

        if slot['is_booked'] or slot_time_obj < current_time:
            slot['is_disabled'] = True

    cursor.execute("SELECT COUNT(*) AS total FROM bookings")
    count = cursor.fetchone()

    conn.close()
    return render_template('index.html', slots=slots, count=count)

@app.route('/book/<int:slot_id>', methods=['GET', 'POST'])
def book(slot_id):
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM slots WHERE id=%s", (slot_id,))
        slot = cursor.fetchone()

        if slot['is_booked']:
            flash("Slot already booked ❌", "danger")
            return redirect('/')

        current_time = datetime.now().strftime("%H:%M")
        slot_time = slot['slot_time'].split('-')[0].strip()
        slot_time_obj = datetime.strptime(slot_time, "%I:%M %p").strftime("%H:%M")

        if slot_time_obj < current_time:
            flash("Cannot book past slot ⛔", "danger")
            return redirect('/')

        try:
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO bookings (name, email, slot_id) VALUES (%s, %s, %s)",
                (name, email, slot_id)
            )

            cursor.execute(
                "UPDATE slots SET is_booked=TRUE WHERE id=%s",
                (slot_id,)
            )

            conn.commit()
            flash("Booking successful ✅", "success")

        except:
            flash("Error booking slot ❌", "danger")

        conn.close()
        return redirect('/')

    return render_template('book.html', slot_id=slot_id)

@app.route('/bookings')
def bookings():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT bookings.name, bookings.email, slots.slot_time, slots.slot_date
        FROM bookings
        JOIN slots ON bookings.slot_id = slots.id
    """)

    data = cursor.fetchall()
    conn.close()

    return render_template('bookings.html', bookings=data)

if __name__ == '__main__':
    app.run(debug=True)