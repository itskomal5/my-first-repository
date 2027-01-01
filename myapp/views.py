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