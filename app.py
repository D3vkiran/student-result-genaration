from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Student, Result
from config import Config
from pdf_generator import generate_result_pdf, generate_grade

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Create tables and default user
with app.app_context():
    db.create_all()
    # Create a default admin user if no users exist
    if User.query.count() == 0:
        admin = User(username='admin', email='admin@example.com')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Default admin user created - Username: admin, Password: admin123")

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    students = Student.query.all()
    return render_template('dashboard.html', students=students)

@app.route('/student/add', methods=['GET', 'POST'])
@login_required
def add_student():
    if request.method == 'POST':
        roll_number = request.form.get('roll_number')
        name = request.form.get('name')
        class_name = request.form.get('class_name')
        
        # Check if student already exists
        existing_student = Student.query.filter_by(roll_number=roll_number).first()
        if existing_student:
            flash('Student with this roll number already exists!', 'error')
            return redirect(url_for('add_student'))
        
        student = Student(roll_number=roll_number, name=name, class_name=class_name)
        db.session.add(student)
        db.session.commit()
        
        flash('Student added successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('add_student.html')

@app.route('/student/<int:student_id>')
@login_required
def view_student(student_id):
    student = Student.query.get_or_404(student_id)
    results = Result.query.filter_by(student_id=student_id).all()
    
    # Calculate totals
    total_marks = sum(r.marks_obtained for r in results)
    total_max = sum(r.max_marks for r in results)
    overall_percentage = (total_marks / total_max * 100) if total_max > 0 else 0
    overall_grade = generate_grade(overall_percentage)
    
    return render_template('view_student.html', 
                         student=student, 
                         results=results,
                         total_marks=total_marks,
                         total_max=total_max,
                         overall_percentage=overall_percentage,
                         overall_grade=overall_grade)

@app.route('/student/<int:student_id>/add_result', methods=['GET', 'POST'])
@login_required
def add_result(student_id):
    student = Student.query.get_or_404(student_id)
    
    if request.method == 'POST':
        subject = request.form.get('subject')
        marks_obtained = float(request.form.get('marks_obtained'))
        max_marks = float(request.form.get('max_marks'))
        
        percentage = (marks_obtained / max_marks * 100) if max_marks > 0 else 0
        grade = generate_grade(percentage)
        
        result = Result(
            student_id=student_id,
            subject=subject,
            marks_obtained=marks_obtained,
            max_marks=max_marks,
            grade=grade
        )
        db.session.add(result)
        db.session.commit()
        
        flash('Result added successfully!', 'success')
        return redirect(url_for('view_student', student_id=student_id))
    
    return render_template('add_result.html', student=student)

@app.route('/student/<int:student_id>/download_pdf')
@login_required
def download_pdf(student_id):
    student = Student.query.get_or_404(student_id)
    results = Result.query.filter_by(student_id=student_id).all()
    
    if not results:
        flash('No results available for this student!', 'error')
        return redirect(url_for('view_student', student_id=student_id))
    
    pdf_buffer = generate_result_pdf(student, results)
    
    filename = f"{student.roll_number}_{student.name.replace(' ', '_')}_result.pdf"
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=filename,
        mimetype='application/pdf'
    )

@app.route('/student/<int:student_id>/delete', methods=['POST'])
@login_required
def delete_student(student_id):
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted successfully!', 'success')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
