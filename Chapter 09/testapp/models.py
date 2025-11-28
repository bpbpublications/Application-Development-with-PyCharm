from django.db import models
from django.urls import reverse


# Create your models here.
class Student(models.Model):
    student_id = models.BigAutoField(primary_key=True)
    fullname = models.CharField(max_length=60)
    gender = models.CharField(max_length=1)
    grade = models.CharField(max_length=2)

    def get_absolute_url(self):
        #return reverse("students", kwargs={"pk": self.pk})
        return reverse("students")

    class Meta:
        db_table = 'student'

    def __str__(self):
        return self.fullname

    def __repr__(self):
        return self.fullname

GENDER_CHOICES = [
    ('M', 'Male'),
    ('F','Female'),
]


class Employee(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=2, choices=GENDER_CHOICES)
    birth_date = models.DateField(blank=True, null=True)
    age = models.IntegerField()

    def __str__(self):
        return self.name