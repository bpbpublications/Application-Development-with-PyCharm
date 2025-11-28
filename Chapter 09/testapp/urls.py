from django.urls import path

from . import views
from .views import StudentsView, StudentCreateView, StudentDeleteView, StudentUpdateView, AddEmployeeView, \
    AddEmployeeView2, AddEmployeeView3

urlpatterns = [
    path("", views.hello, name="hello"),
    path("employee/add/", AddEmployeeView.as_view(), name="emp-add"),
    path("employee/add2/", AddEmployeeView2.as_view(), name="emp-add2"),
    path("employee/add3/", AddEmployeeView3.as_view(), name="emp-add3"),
    path("students/", StudentsView.as_view(), name="students"),
    path("students/add/", StudentCreateView.as_view(), name="student-add"),
    path("students/<int:pk>/", StudentUpdateView.as_view(), name="student-update"),
    path("students/<int:pk>/delete/", StudentDeleteView.as_view(), name="student-delete"),
]