Railway Ticket Reservation System
 A clean, simple, and professional (yet human-written) README
 📌 Project Overview
 This project is a Python + SQLite based Railway Ticket Reservation System. The main purpose behind
 creating this system was to learn how real reservation workflows operate—such as booking tickets,
 storing data, updating seat counts, and managing user inputs. 
I intentionally kept the design simple and practical so the logic is easy to follow and the project remains
 suitable for academic submission.
 🚆 What This System Can Do
 This project focuses on the core functionalities of a basic reservation system:
 1. View Available Trains
 Shows all the trains, including: - Train number - Train name - Source → Destination - Seats available 
Fare per seat
 2. Book Tickets
 Users can book seats by: - Entering passenger name - Selecting train number - Entering number of
 seats
 The system checks availability, calculates total fare, stores the booking, and updates seats.
 3. View All Bookings
 Displays all confirmed tickets with: - Ticket ID - Passenger name - Train number - Seats booked - Total
 fare
 4. Cancel Tickets
 Cancellations are handled using the Ticket ID. Seats are restored back to the train automatically.
 🛠
 ️ Technologies Used
 • 
• 
• 
Python 3 → Core programming
 SQLite (sqlite3) → Database storage
 Console/Terminal → User interface
 1
The goal was to use lightweight and accessible tools so the project runs easily on any system.
 ▶
 ️ How to Run the Project
 1. 
2. 
3. 
4. 
5. 
Make sure Python is installed on your system.
 Download the project folder.
 Open the terminal inside the folder.
 Run the program using: 
python main.py
 The database file 
railway.db will be created automatically.
 No additional setup is required.
 📁 Folder Structure
 Railway-Reservation-System/
 │── main.py
 │── railway.db     (generated automatically)
 │── README.md
 └── Project_Report.pdf / .docx
 📊 Database Structure
 1. trains table
 Contains core train details: - train_no - name - source - destination - seats - fare
 2. bookings table
 Stores user bookings: - ticket_id (auto-generated) - passenger - train_no - seats_booked - total_fare
 🌟 Why This Project
 The reason for choosing this topic was to understand how booking systems are structured from the
 backend. This system helped me learn: - How Python interacts with a database - How bookings and
 cancellations affect stored data - How to design a clean workflow using functions - How to structure a
 beginner-friendly project
 2
�
� Future Improvements
 In future versions, the system can be expanded with: - Train timing and schedule data - AC/Sleeper seat
 classes - Ticket PDF download option - User login / authentication - PNR-based search system
 These additions would bring the system closer to an actual railway booking portal.
 👤 Author
 Ujjaval Gupta Student – VIT Bhopal University
 If you want, I can also generate a more formal academic version or a more stylish GitHub version of the
 README.
 
