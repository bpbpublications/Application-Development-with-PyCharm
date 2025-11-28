from django import forms
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.template import context
from django.views import View
from django.views.generic import ListView, FormView

from testapp.forms import EmployeeForm, EmployeeModelForm
from testapp.models import Student, Employee
from django.urls import reverse_lazy, reverse
from django.views.generic.edit import CreateView, DeleteView, UpdateView


# Create your views here.

def hello(request):
    return HttpResponse("<H1>Hello from our test application!</H1>")


def view_students(request):
    students = Student.objects.all()
    return HttpResponse("Students: {}".format(list(students)))


class StudentsView(ListView):
    model = Student
    template_name = "testapp/students.html"

    # optional method if we need to override the query
    # def get_queryset(self):
    # return Student.objects.filter(student_id=1)


class StudentCreateView(CreateView):
    model = Student
    fields = ["fullname", "gender", "grade"]


class StudentUpdateView(UpdateView):
    model = Student
    fields = ["fullname", "gender", "grade"]


class StudentDeleteView(DeleteView):
    model = Student
    success_url = reverse_lazy("students")


class StudentView(View):
    def get(self, request):
        students = Student.objects.all()
        return HttpResponse("<H1>Students</H1> <p> {}".format(list(students)))


class AddEmployeeView(View):

    def get(self, request):
        form = EmployeeForm()
        context = {'form': form}
        return render(self.request, 'testapp/employee_form.html', context)

    def post(self, request):
        context = {}
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = Employee()
            employee.name = form.cleaned_data['first_name'] + " " + form.cleaned_data['last_name']
            employee.age = form.cleaned_data['age']
            employee.save()
            return HttpResponseRedirect(reverse('hello'))
        else:
            context['form'] = form
            return render(request, 'testapp/employee_form.html', context)


class AddEmployeeView2(View):

    def get(self, request):
        form = EmployeeModelForm()
        context = {'form': form}
        return render(self.request, 'testapp/employee_form.html', context)

    def post(self, request):
        context = {}
        form = EmployeeModelForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('hello'))
        else:
            context['form'] = form
            return render(request, 'testapp/employee_form.html', context)


GENDER_CHOICES = [
    ('M', 'Male'),
    ('F', 'Female'),
    ('NA', 'Not Specified'),
]


class AddEmployeeView3(CreateView):
    model = Employee
    fields = ['name', 'age', 'gender', 'birth_date']
    labels = {'name': 'Full name', 'age': 'Age'}
    success_url = reverse_lazy('hello')
    template_name = 'testapp/employee_form.html'

    def get_form(self, form_class=None):
        form = super(AddEmployeeView3, self).get_form(form_class)
        form.fields['birth_date'].widget = forms.SelectDateWidget()
        form.fields['gender'].widget = forms.Select(choices=GENDER_CHOICES)

        return form
