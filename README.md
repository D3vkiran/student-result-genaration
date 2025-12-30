# Student Result Generation Web App

A comprehensive web application for managing student results with PDF generation capability, built with Python Flask.

## Features

- 🔐 **User Authentication** - Secure login system with Flask-Login
- 👨‍🎓 **Student Management** - Add, view, and delete students
- 📊 **Result Generation** - Add subject-wise marks and grades
- 📄 **PDF Export** - Download professional result cards in PDF format
- 📈 **Auto Grade Calculation** - Automatic grade calculation based on percentage
- 💻 **Responsive Design** - Works on desktop and mobile devices

## Grade System

- **A+**: 90% and above
- **A**: 80% - 89%
- **B**: 70% - 79%
- **C**: 60% - 69%
- **D**: 50% - 59%
- **F**: Below 50% (Fail)

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Navigate to the project directory**
   ```powershell
   cd "c:\Users\91914\Downloads\student result"
   ```

2. **Install required packages**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```powershell
   python app.py
   ```

4. **Access the application**
   - Open your web browser
   - Go to: `http://localhost:5000`

## Default Login Credentials

- **Username**: `admin`
- **Password**: `admin123`

⚠️ **Important**: Change these credentials in production!

## Usage Guide

### 1. Login
- Use the default credentials to log in
- You'll be redirected to the dashboard

### 2. Add a Student
- Click "Add New Student" button
- Fill in:
  - Roll Number (unique identifier)
  - Student Name
  - Class (e.g., 10th A, 12th Science)
- Click "Add Student"

### 3. Add Results
- From the dashboard, click "Add Result" for a student
- Enter:
  - Subject name
  - Marks obtained
  - Maximum marks
- Grade is calculated automatically
- Repeat for multiple subjects

### 4. View Results
- Click "View" to see complete student details
- See all subjects with marks and grades
- View overall percentage and grade

### 5. Download PDF
- On the student details page, click "Download PDF"
- Get a professionally formatted result card
- PDF includes all subjects and overall performance

## Project Structure

```
student result/
│
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── models.py               # Database models
├── pdf_generator.py        # PDF generation logic
├── requirements.txt        # Python dependencies
│
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   ├── login.html         # Login page
│   ├── dashboard.html     # Main dashboard
│   ├── add_student.html   # Add student form
│   ├── view_student.html  # Student details & results
│   └── add_result.html    # Add result form
│
└── static/                # Static files
    └── css/
        └── style.css      # Application styles
```

## Database

The application uses SQLite database (`students.db`) which is created automatically on first run. It includes:

- **Users table** - For authentication
- **Students table** - Student information
- **Results table** - Student marks and grades

## Technologies Used

- **Backend**: Flask 3.0.0
- **Authentication**: Flask-Login 0.6.3
- **Database**: SQLite with Flask-SQLAlchemy 3.1.1
- **PDF Generation**: ReportLab 4.0.7
- **Password Hashing**: Werkzeug 3.0.1
- **Frontend**: HTML5, CSS3

## Features in Detail

### Authentication System
- Secure password hashing with Werkzeug
- Session management with Flask-Login
- Protected routes requiring login

### Student Management
- CRUD operations for students
- Unique roll number validation
- Cascading delete (removes all associated results)

### Result Management
- Multiple subjects per student
- Automatic percentage calculation
- Grade assignment based on performance
- Individual subject tracking

### PDF Generation
- Professional result card format
- School header and student details
- Tabulated subject-wise results
- Overall performance summary
- Pass/Fail status indication

## Customization

### Changing Grade Criteria
Edit the `generate_grade()` function in [pdf_generator.py](pdf_generator.py):

```python
def generate_grade(percentage):
    if percentage >= 90:
        return 'A+'
    # Modify thresholds as needed
```

### Customizing PDF Layout
Modify the `generate_result_pdf()` function in [pdf_generator.py](pdf_generator.py) to change:
- Header text
- Colors
- Table styling
- Footer content

### Adding More Users
After logging in as admin, you can add users programmatically or extend the app with a user management interface.

## Security Notes

- Change the `SECRET_KEY` in production
- Use environment variables for sensitive data
- Implement proper user management
- Add HTTPS in production
- Validate all user inputs

## Troubleshooting

### Port Already in Use
If port 5000 is busy, modify [app.py](app.py):
```python
app.run(debug=True, port=5001)
```

### Database Issues
Delete `students.db` and restart the app to recreate the database.

### PDF Generation Issues
Ensure ReportLab is properly installed:
```powershell
pip install --upgrade reportlab
```

## Future Enhancements

- [ ] Email result cards to students
- [ ] Bulk import students from CSV
- [ ] Attendance tracking
- [ ] Multiple user roles (admin, teacher)
- [ ] Advanced analytics and charts
- [ ] Export to Excel
- [ ] Student photo upload
- [ ] Semester/term-wise results

## License

This project is free to use for educational purposes.

## Support

For issues or questions, please check:
- Python version compatibility
- All dependencies are installed
- Database file permissions
- Port availability

---

**Created with ❤️ using Python Flask**
