
from django.shortcuts import render
from django.http import Http404

# Hardcoded student data
students = [
    {
        'id': 1,
        'name': 'Arun',
        'age': 21,
        'course': 'Python Full Stack',
        'city': 'Chennai'
    },
    {
        'id': 2,
        'name': 'Priya',
        'age': 22,
        'course': 'Data Science',
        'city': 'Coimbatore'
    },
    {
        'id': 3,
        'name': 'Kumar',
        'age': 20,
        'course': 'Web Development',
        'city': 'Chennai'
    },
    {
        'id': 4,
        'name': 'Divya',
        'age': 21,
        'course': 'Python Programming',
        'city': 'Madurai'
    }
]


# Home view - display students and search by city
def home(request):

    city = request.GET.get('city')

    student_list = students

    if city:
        student_list = [
            student for student in students
            if student['city'].lower() == city.lower()
        ]

    context = {
        'students': student_list,
        'city': city
    }

    return render(request, 'students/home.html', context)


# Student detail view
def student_detail(request, id):

    student = None

    for item in students:
        if item['id'] == id:
            student = item
            break

    if student is None:
        raise Http404("Student not found")

    return render(
        request,
        'students/detail.html',
        {'student': student}
    )
