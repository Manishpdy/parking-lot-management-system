# parking-lot-management-system
A web-based Parking Lot Management System to manage vehicle entries, exits, parking slots &amp; records — built with HTML, CSS, Flask &amp; MySQL.

# 🚗 Parking Lot Management System

A web-based system to manage vehicle entries, exits, parking slots, and parking records in an organized and efficient way — built as a hands-on learning project to strengthen full-stack development skills.

## 🚧 Project Status: In Progress

This project is being built and documented step-by-step as part of an ongoing learning series.

**✅ Completed:**
- User Login & Registration
- Admin Dashboard (live parking overview)
- Vehicle Entry Module (with auto slot assignment)
- Vehicle Exit Module (auto duration & charge calculation)
- Parking Status (real-time slot layout — available/occupied)
- Waiting Queue Management
- Vehicle History & Reports (with date filter & search)
- Database design & Flask backend integration

**🔜 Upcoming:**
- Admin authentication & role-based access
- Notifications/alerts for full parking lot
- Deployment (live demo link)
- UI polish & mobile responsiveness

## ✨ Features

- **Vehicle Entry** — Capture vehicle number, owner name, mobile number, and vehicle type. Slot is auto-assigned based on availability, with vehicle-type-wise parking rates (Car/Bike/SUV).
- **Vehicle Exit** — Search parked vehicle, auto-calculate parking duration and charge.
- **Parking Status** — Live visual layout of all slots (green = available, red = occupied) with real-time counts.
- **Waiting Queue** — Automatically manages vehicles waiting for a slot (FIFO), and auto-assigns slots as they free up.
- **Vehicle History** — Full record of all parked vehicles with entry/exit time, duration, charge, and status. Supports date-range filtering and search.
- **Dashboard** — Quick overview: total/occupied/available slots, waiting queue status, today's revenue, and recent activity.

## ⚙️ Tech Stack

- **Frontend:** HTML, CSS
- **Backend:** Python (Flask)
- **Database:** MySQL (SQL)

## 🗄️ Database Structure

- `users` — login/registration data
- `vehicles` — vehicle & owner details
- `parking_slots` — slot number and status (Available/Occupied)
- `vehicle_history` — completed entry/exit records with charges
- `waiting_queue` — vehicles waiting for slot assignment

## 📸 Screenshots

_Add screenshots of each module here (Login, Dashboard, Vehicle Entry, Vehicle Exit, Parking Status, Waiting Queue, Vehicle History)._

## 🚀 Getting Started

```bash
# Clone the repository
git clone https://github.com/<your-username>/parking-lot-management-system.git
cd parking-lot-management-system

# Install dependencies
pip install -r requirements.txt

# Set up the MySQL database
# Import the provided SQL schema into your MySQL server

# Run the Flask app
python app.py
```

## 📌 About This Project

This project is part of a personal learning journey in web development — building a real-world, full-stack application from UI design through to backend and database integration. Progress updates are shared regularly on [LinkedIn].

## 🤝 Freelance / Collaboration

Open to freelance web development projects. If you need a custom web application or management system built, feel free to reach out.

## 📄 License

This project is open for learning purposes. Feel free to fork and explore.
