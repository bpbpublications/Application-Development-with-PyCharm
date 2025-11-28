from django.core.exceptions import ValidationError
from django import forms
from django.forms import ModelForm

from testapp.models import Employee


GENDER_CHOICES = [
    ('M', 'Male'),
    ('F','Female'),
    ('NA', 'Not Specified'),
]
class EmployeeForm(forms.Form):
    first_name = forms.CharField(label='First Name ', widget=
    forms.TextInput(attrs={'maxlength': 50, 'class': 'form_input'}))

    last_name = forms.CharField(label='Last Name', widget=
    forms.TextInput(attrs={'maxlength': 50, 'class': 'form_input'}))

    age = forms.IntegerField(label='Age', widget=
    forms.TextInput(attrs={'class': 'form_input'}))

    gender = forms.ChoiceField(choices = GENDER_CHOICES)
    birth_date = forms.DateField(widget=forms.SelectDateWidget())

    def clean_age(self):
        age_in = self.cleaned_data['age']
        if age_in > 60 or age_in < 18:
            raise ValidationError('Invalid age')

        return age_in


class EmployeeModelForm(ModelForm):
    def clean_age(self):
        age_in = self.cleaned_data['age']
        if age_in > 60 or age_in < 18:
            raise ValidationError('Invalid age')
        return age_in

    class Meta:
        model = Employee
        fields = ['name', 'age', 'gender','birth_date']
        labels = {'name':'Full name', 'age':'Age'}
        widgets = {'gender':forms.Select(choices = GENDER_CHOICES),
                   'birth_date': forms.SelectDateWidget}
