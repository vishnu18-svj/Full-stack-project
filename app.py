from flask import Flask, render_template, request, redirect, url_for, g, abort
import sqlite3
from datetime import datetime
import os

DATABASE = os.path.join(os.path.dirname(__file__), 'bookings.db')

app = Flask(__name__)

# ----------------------
# Database helpers
# ----------------------

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            event_name TEXT NOT NULL,
            tickets INTEGER NOT NULL,
            date_created TEXT NOT NULL
        );
        """
    )
    conn.commit()


@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


# ----------------------
# Sample events
# ----------------------
SAMPLE_EVENTS = [
    {
        'id': 1,
        'title': 'Tech Expo 2025',
        'venue': 'Innovation Hall',
        'price': 500,
        'currency': '₹',
        'date': 'March 15, 2025',
        'category': 'Technology',
        'description': 'Explore cutting-edge technology, startups, and demos.',
        'image': 'https://images.unsplash.com/photo-1551836022-d5d88e9218df?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 2,
        'title': 'Music Night',
        'venue': 'City Arena',
        'price': 800,
        'currency': '₹',
        'date': 'March 20, 2025',
        'category': 'Entertainment',
        'description': 'An evening of live bands and performances.',
        'image': 'https://images.unsplash.com/photo-1511379938547-c1f69419868d?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 3,
        'title': 'Food Festival',
        'venue': 'Central Grounds',
        'price': 400,
        'currency': '₹',
        'date': 'March 22, 2025',
        'category': 'Food & Drink',
        'description': 'Taste cuisines from around the world.',
        'image': 'https://images.unsplash.com/photo-1473093295043-cdd812d0e601?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 4,
        'title': 'Art & Craft Workshop',
        'venue': 'Creative Studio',
        'price': 300,
        'currency': '₹',
        'date': 'March 25, 2025',
        'category': 'Workshop',
        'description': 'Hands-on workshop for art lovers.',
        'image': 'https://images.unsplash.com/photo-1513364776144-60967b0f800f?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 5,
        'title': 'Startup Pitch Night',
        'venue': 'Business Hub',
        'price': 600,
        'currency': '₹',
        'date': 'March 28, 2025',
        'category': 'Business',
        'description': 'Watch innovative startups pitch their ideas to investors.',
        'image': 'https://images.unsplash.com/photo-1559136555-9303baea8ebd?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 6,
        'title': 'Comedy Stand-Up Show',
        'venue': 'Laughter Lounge',
        'price': 450,
        'currency': '₹',
        'date': 'March 30, 2025',
        'category': 'Entertainment',
        'description': 'An evening full of laughter with top comedians.',
        'image': 'https://images.unsplash.com/photo-1585699324551-f6c309eedeca?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 7,
        'title': 'Yoga & Wellness Retreat',
        'venue': 'Serenity Gardens',
        'price': 350,
        'currency': '₹',
        'date': 'April 2, 2025',
        'category': 'Health',
        'description': 'Rejuvenate your mind and body with yoga and meditation.',
        'image': 'https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 8,
        'title': 'Photography Masterclass',
        'venue': 'Visual Arts Center',
        'price': 550,
        'currency': '₹',
        'date': 'April 5, 2025',
        'category': 'Workshop',
        'description': 'Learn professional photography techniques from experts.',
        'image': 'https://images.unsplash.com/photo-1452587925148-ce544e77e70d?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 9,
        'title': 'Gaming Tournament',
        'venue': 'E-Sports Arena',
        'price': 700,
        'currency': '₹',
        'date': 'April 8, 2025',
        'category': 'Gaming',
        'description': 'Compete in popular games and win exciting prizes.',
        'image': 'https://images.unsplash.com/photo-1542751371-adc38448a05e?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 10,
        'title': 'Wine Tasting Evening',
        'venue': 'The Vineyard',
        'price': 900,
        'currency': '₹',
        'date': 'April 10, 2025',
        'category': 'Food & Drink',
        'description': 'Sample premium wines from around the world.',
        'image': 'https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 11,
        'title': 'Dance Workshop',
        'venue': 'Rhythm Studio',
        'price': 400,
        'currency': '₹',
        'date': 'April 12, 2025',
        'category': 'Workshop',
        'description': 'Learn contemporary and hip-hop dance styles.',
        'image': 'https://images.unsplash.com/photo-1508700929628-666bc8bd84ea?q=80&w=1200&auto=format&fit=crop'
    },
    {
        'id': 12,
        'title': 'Book Reading & Discussion',
        'venue': 'Literary Cafe',
        'price': 250,
        'currency': '₹',
        'date': 'April 15, 2025',
        'category': 'Literature',
        'description': 'Meet authors and discuss bestselling books.',
        'image': 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?q=80&w=1200&auto=format&fit=crop'
    },
]


# ----------------------
# Routes
# ----------------------
@app.before_request
def before_request():
    init_db()


@app.route('/')
def index():
    return render_template('index.html', events=SAMPLE_EVENTS)


@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        event_name = request.form.get('event', '').strip()
        tickets = request.form.get('tickets', '').strip()

        # Basic server-side validation
        if not name or not email or not event_name or not tickets:
            return render_template('book.html', events=SAMPLE_EVENTS, preselected_event=event_name, error="All fields are required."), 400
        try:
            tickets = int(tickets)
        except ValueError:
            return render_template('book.html', events=SAMPLE_EVENTS, preselected_event=event_name, error="Tickets must be a number."), 400

        if tickets < 1 or tickets > 10:
            return render_template('book.html', events=SAMPLE_EVENTS, preselected_event=event_name, error="Tickets must be between 1 and 10."), 400

        # Insert into DB
        conn = get_db()
        now_iso = datetime.now().isoformat(timespec='seconds')
        cur = conn.execute(
            'INSERT INTO bookings (name, email, event_name, tickets, date_created) VALUES (?, ?, ?, ?, ?)',
            (name, email, event_name, tickets, now_iso)
        )
        conn.commit()
        booking_id = cur.lastrowid
        return redirect(url_for('success', id=booking_id))

    # GET request
    preselected_event = request.args.get('event', default='')
    return render_template('book.html', events=SAMPLE_EVENTS, preselected_event=preselected_event)


@app.route('/success')
def success():
    booking_id = request.args.get('id')
    if not booking_id:
        abort(400, description='Missing booking id')
    try:
        booking_id_int = int(booking_id)
    except ValueError:
        abort(400, description='Invalid booking id')

    conn = get_db()
    row = conn.execute('SELECT * FROM bookings WHERE id = ?', (booking_id_int,)).fetchone()
    if not row:
        abort(404, description='Booking not found')

    # Generate a human-friendly ticket number based on id
    ticket_number = f"TCKT{1000 + row['id']}"

    return render_template('success.html', booking=row, ticket_number=ticket_number)


if __name__ == '__main__':
    # Ensure DB exists before first request in debug-less environments
    with app.app_context():
        init_db()
    app.run(debug=True)
