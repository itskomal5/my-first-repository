from django.shortcuts import render
from django.http import HttpResponse

STUDENTS = [
    {"name": "komal zahra", "std_id": "BSAI-4191", "class": "BSAI", "section": "B", "roll_no": "12", "academic_year": "2025-2029", "gender": "Female", "religion": "Islam", "blood_group": "O+"},
    {"name": "Nadia", "std_id": "BSCS-12345", "class": "BSCS", "section": "A", "roll_no": "12", "academic_year": "2023-2024", "gender": "female", "religion": "Islam", "blood_group": "O+"},
]

SUBJECTS = ["Web Engineering", "Database Systems", "Operating Systems",
            "Software Design", "Computer Networks"]

def make_result(name, marks):
    total = sum(marks)
    total_max = len(marks) * 100
    percentage = round(total / total_max * 100, 2)

    return {
        "name": name,
        "subjects": [{"title": t, "marks": m} for t, m in zip(SUBJECTS, marks)],
        "total": total,
        "total_max": total_max,
        "percentage": percentage,
    }

RESULTS = [
    make_result("komal zahra", [92, 85, 74, 66, 55]),
    make_result("Nadia", [88, 95, 79, 82, 45]),
]

def home(request):
    return HttpResponse("<h1>Welcome to My Website</h1> <a href='/profile/'>Profile</a> | <a href='/hobbies/'>Hobbies</a> | <a href='/education/'>Education</a> | <a href='/goals/'>Goals</a>")

def profile(request):
    return HttpResponse("<h1>My Profile</h1> Name: Komal <br> Qualification: BS CS <br> Skills: Python, Django")

def hobbies(request):
    return HttpResponse("<h1>My Hobbies</h1> 1. Reading <br> 2. Coding <br> 3. Travelling")

def education(request):
    return HttpResponse("<h1>My Education</h1> Matric <br> FSc <br> BS Computer Science")

def goals(request):
    return HttpResponse("<h1>My Goals</h1> My goal is to become a Python Developer")

def student_profile(request, name):
    return HttpResponse(f"<h1>Student Name is: {name}</h1>")

def my_intro(request):
    student = STUDENTS[0]

    students = {
        'name': student['name'],
        'student_id': student['std_id'],
        'class': student['class'],
        'section': student['section'],
        'roll': student['roll_no'],
        'year': student['academic_year'],
        'gender': student['gender'],
        'religion': student['religion'],
        'blood': student['blood_group'],
    }

    languages = ['Python', 'C', 'Java', 'PHP']

    qualification = [
        ['Matric', '85%', '2023'],
        ['Intermediate', '80%', '2025'],
        ['BSAI', 'In Progress', '2029'],
    ]

    return render(request, 'file.html', {
        'students': students,
        'languages': languages,
        'qualification': qualification,
        'results': RESULTS,
    })
def contact_us(request):
    name = request.GET.get('name')
    email = request.GET.get('email')
    message = request.GET.get('message')

    context = {
        'name': name,
        'email': email,
        'message': message,
    }
    return render(request, 'contact.html', context)

def contact(request):
    context = {}
    if request.method =="GET" and request.GET.get("name"):
        context = {"success": True, "name": request.GET.get("name")}
    return render(request, "contact.html", context)

def registration(request):
    context = {}
    if request.method == "POST":
        context = {"success": True, "name": request.POST.get("name")}
    return render(request, "registration.html", context)
def about(request):
    return render(request, "about.html")
STUDENTS_LIST = [
    {"id": 1, "name": "Komal Zahra", "roll_no": "BSAI-4191", "course": "BS Artificial Intelligence", "semester": "4th", "age": 20, "gender": "Female", "section": "B", "email": "komal@example.com", "phone": "0300-1234567", "city": "Gilgit", "blood_group": "O+", "hobbies": "Coding, Reading", "bio": "I am a BSAI student interested in Python and Django."},
    {"id": 2, "name": "Ejaz Hussain", "roll_no": "BSCS-12345", "course": "BS Software Enginering", "semester": "3rd", "age": 20, "gender": "male", "section": "A", "email": "Ejaz@example.com", "phone": "0301-1234567", "city": "Skardu", "blood_group": "O+", "hobbies": "Designing, Photography", "bio": "I am interested in web development."},
    {"id": 3, "name": "sakina", "roll_no": "BSCS-102", "course": "BS Computer Science", "semester": "6th", "age": 21, "gender": "Female", "section": "A", "email": "sakina@example.com", "phone": "0302-1234567", "city": "Gilgit", "blood_group": "B+", "hobbies": "Football, Gaming", "bio": "I love programming and problem solving."},
    {"id": 4, "name": "Iraj Fatima", "roll_no": "BSIT-201", "course": "BS Software Engineering", "semester": "4th", "age": 22, "gender": "Female", "section": "B", "email": "Iraj@example.com", "phone": "0303-1234567", "city": "Gilgit", "blood_group": "A+", "hobbies": "Reading, Painting", "bio": "I am interested in UI/UX design."},
    {"id": 5, "name": "muhadissah", "roll_no": "BSSE-301", "course": "BS Information Technology Software Engineering", "semester": "6th", "age": 21, "gender": "Female", "section": "A",("name"):("Muhadissah"), ("roll_no"):("BSSE-301"), ("course"):("BS Information Technonlogy"), ("semester"):("6th"), ("age"):(21), ("gender"):("Female"), ("section"):("A"), ("email"):("muhadissah@example.com"), ("phone"):("0304-1234567"), ("city"):("Gilgit"), ("blood_group"):("AB+"), ("hobbies"):("Cricket, Music"), ("bio"):("I want to become a software engineer.")},
]

def students_list(request):
    return render(request, "students.html", {"students": STUDENTS_LIST})

def student_detail(request, id):
    student = None
    for s in STUDENTS_LIST:
        if s["id"] == id:
            student = s
            break
    return render(request, "student_detail.html", {"student": student})