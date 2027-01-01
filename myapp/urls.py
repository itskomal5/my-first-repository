from django.urls import path
from myapp import views
urlpatterns = [
    path('stdinfo/', views.my_intro),
    path('contact/', views.contact),
    path('registration/', views.registration),
    path('about/', views.about, name='about'),
    path('students/', views.students_list, name='students'),
    path('students/<int:id>/', views.student_detail, name='student_detail'),
]