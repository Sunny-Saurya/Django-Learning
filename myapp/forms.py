from django import forms
from .models import (
    Post,
    Product,
    Review,
    SunnyDetails,
    UserProfile,
)
class StudentForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100)
    age = forms.IntegerField(label='Age')
    email = forms.EmailField(label='Email')
    course = forms.CharField(label='Course', max_length=100)
    best_friend = forms.CharField(label='Best Friend', max_length=100, required=False)
    phone = forms.CharField(label='Phone', max_length=100, required=False)
    
    

class StudentForm(forms.ModelForm):
    class Meta:
        model = SunnyDetails
        fields = '__all__'
    
class RegisterForm(forms.Form):
    username = forms.CharField(label="Username", max_length=100)
    email = forms.EmailField(label="Email")
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput
    )


class LoginForm(forms.Form):
    username = forms.CharField(label="Username")
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput
    )


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'

class UserRegistrationForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = '__all__'

    
class ReviewForm(forms.ModelForm):
    class Meta: 
        model = Review
        fields = '__all__'


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'









class Registeration_Form(forms.Form):
    username = forms.CharField(max_length=100)
    email = form.EmailField()
    password = form.CharField()

class Login_Form(forms.Form):
    email = form.EmailField()
    password = form.CharField()

class Greet_form(forms.Form):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField()
    email = forms.EmailField()

    