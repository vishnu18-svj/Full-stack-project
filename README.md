# Mini Event Booking and Ticketing Website

A complete full-stack web application built with Flask, Bootstrap, HTML5, JavaScript, and jQuery for booking event tickets.

## 📁 Project Structure

```
fullstackproject/
├── static/
│   ├── style.css          # Custom CSS styling
│   └── script.js          # jQuery form validation and UI effects
├── templates/
│   ├── base.html          # Base template with navbar and footer
│   ├── index.html         # Homepage with event listings
│   ├── book.html          # Booking form page
│   └── success.html       # Confirmation page
├── app.py                 # Flask backend with routes and database
├── requirements.txt       # Python dependencies
├── bookings.db           # SQLite database (auto-created)
└── README.md             # This file
```

## 🚀 Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

### 3. Open in Browser

Navigate to: **http://127.0.0.1:5000/**

## ✨ Features

- **Homepage (/)**: Browse upcoming events with images, descriptions, and prices
- **Booking Page (/book)**: Fill out a form to book tickets with client-side validation
- **Confirmation Page (/success)**: View booking details and unique ticket number
- **SQLite Database**: Stores all booking records persistently
- **Responsive Design**: Bootstrap-powered UI that works on all devices
- **Form Validation**: jQuery-based validation for name, email, event, and ticket count

## 🎯 Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, Bootstrap 5.3
- **Behavior**: JavaScript, jQuery 3.7
- **Database**: SQLite3
- **Templating**: Jinja2

## 📝 Sample Events

1. **Tech Expo 2025** - Innovation Hall - ₹500
2. **Music Night** - City Arena - ₹800
3. **Food Festival** - Central Grounds - ₹400
4. **Art & Craft Workshop** - Creative Studio - ₹300

## 🎓 Academic Project Guidelines Compliance

✅ Small but complete project  
✅ Frontend with HTML5 semantic tags and Bootstrap  
✅ Minimal custom CSS in `static/style.css`  
✅ JavaScript + jQuery validation in `static/script.js`  
✅ Flask backend with proper routing  
✅ SQLite database integration  
✅ Jinja2 templating  
✅ Unique ticket number generation  

## 📊 Database Schema

**bookings** table:
- `id` (INTEGER, PRIMARY KEY)
- `name` (TEXT)
- `email` (TEXT)
- `event_name` (TEXT)
- `tickets` (INTEGER)
- `date_created` (TEXT)

## 🔧 Troubleshooting

If you encounter any issues:
- Ensure Python 3.7+ is installed
- Check that all dependencies are installed: `pip list`
- Verify Flask is running on port 5000
- Database will be created automatically on first run

---

**Built with ❤️ for academic learning**
