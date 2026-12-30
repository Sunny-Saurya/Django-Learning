from django.shortcuts import render, redirect
from django.http import Http404, HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .forms import (
    LoginForm,
    PostForm,
    ProductForm,
    RegisterForm,
    ReviewForm,
    StudentForm,
    UserRegistrationForm,
)
from .models import Book, Post, Product, Review
from .forms import StudentForm

def home(request):
    return render(request, 'myapp/page.html', {
        'title': 'Welcome',
        'description': 'A simple Django website.',
        'active_page': 'home',
    })


def about(request):
    return render(request, 'myapp/page.html', {
        'title': 'About this project',
        'description': 'A simple website built with Django.',
        'active_page': 'about',
    })


def contact(request):
    return render(request, 'myapp/page.html', {
        'title': 'Contact',
        'description': 'Thanks for stopping by. Get in touch soon.',
        'active_page': 'contact',
    })

def name(request):
    name = request.GET.get('name', 'Guest')
    return HttpResponse(f'Hello, {name}! Welcome to our website.')

def studentId(request, id):
    return HttpResponse(f"Student ID: {id}")

def student_list(request):
    students = ['Sunny', 'Tannu', "Taaannniee", "Sunnnyyyy"]
    result = "<h1>Student</h1>"

    for stud in students:
        result += f"<p>{stud}</p>"

    return HttpResponse(result)

def student_id(request, id):
    stud = {
        101 : "Sunny",
        102 : "Tannu", 
        103 : "Taaannniee",
        104 : "Sunnnyyyy"
    }

    if id not in stud: 
        raise Http404("Student not found !")
    
    return HttpResponse(f"Name of Student is : {stud[id]}")

def student_home(request):
    return render(request, 'myapp/home.html')

def student_details(request):

    context = {
        "name": "Sunny",
        "age": 21,
        "email": "sunny@example.com",
        "course": "Computer Science & Engineering",
        "skills": ["Python", "Django", "JavaScript", "HTML", "CSS"],
        "marks": 95
    }

    return render(request, 'myapp/studentDetails.html', context)




def register_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            print(data)

            return redirect('success')

    else:
        form = StudentForm()

    return render(request, 'myapp/register.html', {'form': form})


def success(request):
    return render(request, 'myapp/success.html')

def set_cookie(request):
    response = HttpResponse("Cookie Set Successfully")
    response.set_cookie('username','Sunny',max_age=3600)

    return response

def get_cookie(request):
    username = request.COOKIES.get('username', "Guest")
    return HttpResponse(f"Hello, {username}!")

def delete_cookie(request):
    response = HttpResponse("Cookie Deleted Successfully")
    response.delete_cookie('username')
    return response


def set_session(request):
    request.session['username'] = 'Sunny'
    request.session['age'] = 21
    request.session['email'] = 'sunnnnyyy@gmail.com'

    return HttpResponse("Session Set Successfully")


def get_session(request):
    username = request.session.get('username', 'Guest')
    age = request.session.get('age', 'N/A')
    email = request.session.get('email', 'N/A')

    return HttpResponse(f"Username: {username}, Age: {age}, Email: {email}")

def delete_session(request):
    request.session.flush()
    return HttpResponse("Session Deleted Successfully")




def home_view(request):
    return render(request, 'myapp/homeyoyo.html')

def user_login(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home_view')

        else:
            return render(
                request,
                'myapp/login.html',
                {'error': 'Invalid username or password'}
            )

    return render(request, 'myapp/login.html')





def register(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(
        request,
        'myapp/register.html',
        {'form': form}
    )

def student_profile(request, id, name):
    return HttpResponse(f"Student Profile - ID: {id}, Name: {name}")

def search_student(request, name=None):
    if name is None:
        name = request.GET.get('name', '')

    name_list = ['sunny', 'tannu', 'taanniee', 'sunnnyyyy']

    if name in name_list:
        return HttpResponse(f"{name} is present in the list.")
    else:
        return HttpResponse(f"{name} is not present in the list.")
    
def register_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')

        if name and email and age:
            return HttpResponse(
                f"""
                Student Registered Successfully!<br>
                Name: {name}<br>
                Email: {email}<br>
                Age: {age}
                """
            )

        else:
            return HttpResponse('All feilds are required !!')

    return render(request, 'myapp/signup.html')

def student_detail(request, id):
    student = {
        101 : "Sunny",
        102 : "Tanny"
    }


    if id not in student:
        raise Http404('Student not Found !')
    else:
        return HttpResponse(f'Student name is : {student[id]} with ID : {id}')
    
def details_json(request):
    students = [
        {"id": 101, "name": "Sunny", "course": "CSE"},
        {"id": 102, "name": "Rahul", "course": "IT"},
        {"id": 103, "name": "Aman", "course": "ECE"}
    ]

    return JsonResponse(students, safe=False);

def student_list(request):
    return render(request, 'myapp/dashboard.html')

def student_dashboard(request):
    student = {
        'name': "Sunny",
        "roll_no": 14,
        "bff" : "Tanny",
        "age": 22
    }

    return render(request, 'myapp/student_dashboard.html', student);

def C(request):
    return render(request, 'myapp/umshome.html')

# def student_form(request):
#     if request.method == "POST":

#         form = StudentForm(request.POST)

#         if form.is_valid():
#             name = form.cleaned_data['name']
#             age = form.cleaned_data['age']
#             email = form.cleaned_data['email']
#             course = form.cleaned_data['course']
#             best_friend = form.cleaned_data['best_friend']
#             phone = form.cleaned_data['phone']

#             return HttpResponse(
#                 f"""
#                 Student Form Submitted Successfully!<br>
#                 Name: {name}<br>
#                 Age: {age}<br>
#                 Email: {email}<br>
#                 Course: {course}<br>
#                 Best Friend: {best_friend}<br>
#                 Phone: {phone}
#                 """
#             )

#         else:

#             return StudentForm()

#     return render(request, 'myapp/myform.html', {'form': StudentForm()})


def register_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            print(data)
            return redirect('success')
    else:
        form = StudentForm()

    return render(request, 'myapp/register.html', {'form': form})

def sunny_details(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data
            form.save()

            print(data)

            return HttpResponse("Sunny Details Saved Successfully!")
    else:
        form = StudentForm()

    return render(request, 'myapp/myform.html', {'form': form})


def student_registration(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            age = form.cleaned_data['age']
            return HttpResponse(
                f"""
                Student Form Submitted Successfully!<br>
                Name: {name}<br>
                Email: {email}<br>
                Age: {age}<br>
                """
            )
        else:
            return render(request, 'myapp/student_registration.html', {'form': form})

    return render(request, 'myapp/student_registration.html', {'form': form})

def category(request):
    book = Book.objects.all()

    return render(request, 'myapp/category.html', {'book': book})


# REGISTER
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            return redirect('signin_view')

    else:
        form = RegisterForm()

    return render(request, 'myapp/signup.html', {'form': form})


# LOGIN
def signin_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect('home_view')

    else:
        form = LoginForm()

    return render(request, 'myapp/signin.html', {'form': form})
    
def logout_view(request):
    logout(request)
    return redirect('signin_view')


def home_view(request):
    return render(request, 'myapp/homeyoyo.html', {
        'user': request.user
    })



# # ADD PRODUCT
# def add_product(request):
#     if request.method == 'POST':
#         form = ProductForm(request.POST)

#         if form.is_valid():
#             form.save()
#             return redirect('product_list')

#     else:
#         form = ProductForm()

#     return render(request, 'myapp/product_form.html', {
#         'form': form
#     })


# # DISPLAY ALL PRODUCTS
# def product_list(request):
#     products = Product.objects.all()

#     return render(request, 'myapp/product_list.html', {
#         'products': products
#     })


# # UPDATE PRODUCT
# def update_product(request, product_id):
#     product = get_object_or_404(Product, id=product_id)

#     if request.method == 'POST':
#         form = ProductForm(request.POST, instance=product)

#         if form.is_valid():
#             form.save()
#             return redirect('product_list')

#     else:
#         form = ProductForm(instance=product)

#     return render(request, 'myapp/product_form.html', {
#         'form': form
#     })


# # SEARCH PRODUCT BY NAME
# def search_product(request):
#     name = request.GET.get('name', '')

#     products = Product.objects.filter(
#         name__icontains=name
#     )

#     return render(request, 'myapp/product_list.html', {
#         'products': products,
#         'search_name': name
#     })


# # DISPLAY LOW STOCK PRODUCTS
# def low_stock(request):
#     products = Product.objects.filter(quantity__lt=10)

#     return render(request, 'myapp/product_list.html', {
#         'products': products
#     })


# # DELETE PRODUCT
# def delete_product(request, product_id):
#     product = get_object_or_404(Product, id=product_id)

#     if request.method == 'POST':
#         product.delete()
#         return redirect('product_list')

#     return render(request, 'myapp/product_confirm_delete.html', {
#         'product': product
#     })





def add_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save();
            return redirect('post_list')
    else:
        form = PostForm()

    return render(request, 'myapp/addpost.html', {'form': form})

def post_list(request):
    posts = Post.objects.all()
    return render(request, 'myapp/postlist.html', {'posts': posts})

def post_detail(request, id):
    post = Post.objects.get(id=id)
    return render(request, 'myapp/postdetail.html', {'post': post})

def update_post(request, id):
    post = Post.objects.get(id = id)

    if request.method == "POST":
        form = PostForm(request.POST, instance=post)

        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm(instance=post)
    
    return render(request, 'myapp/updatepost.html', {'form': form})

def delete_post(request, id):
    post = Post.objects.get(id=id)

    if request.method == "POST":
        post.delete()
        return redirect('post_list')

    return render(request, 'myapp/deletepost.html', {'post': post})

def search_post(request):
    query = request.GET.get('query', '')
    post = Post.objects.filter(title__icontains=query)
    return render(request, 'myapp/postlist.html', {'posts': post})





def user_profile_view(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('profile_success')

    else:
        form = UserRegistrationForm()

    return render(request, 'myapp/user_registration.html', {'form': form})


def profile_success(request):
    return render(request, 'myapp/profile_success.html')


def user_view(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('profile_success')
    else:
        form = UserRegistrationForm()

    return render(request, 'myapp/user_registration.html', {'form': form})

def product_view(request):
    if request.method == "POST":
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('product_success')
    else:
        form = ProductForm()

    return render(request, 'myapp/product_view.html', {'form': form})

def review_view(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('review_success')
    else:
        form = ReviewForm()

    return render(request, 'myapp/review_view.html', {'form': form})


def all_review(request):
    reviews = Review.objects.all()
    return render(request, 'myapp/review_list.html', {'reviews': reviews})

def fetch_review(request, id):
    review = Review.objects.get(id=id)
    return render(request, 'myapp/review_detail.html', {'review': review})

def set_cookie_view(request):
    response = HttpResponse("Cookie Set Successfully")
    response.set_cookie('username', 'Sunny', max_age=1500, secure=True)
    return response

def get_cookie_view(request):
    username = request.COOKIES.get('username', 'Guest')
    return HttpResponse(f"Hello, {username}!")

def delete_cookie_view(request):
    response = HttpResponse("Cookie Deleted Successfully")
    response.delete_cookie('username')
    return response

def register_view_poll(request):
    if request.method == "POST":
        form = Registeration_Form(request.POST)

        if form.is_valid():
            form.save();
            return redirect('register_success')

    else : 
        form = Registeration_Form()

    return render(request, 'myapp/register_poll.html', {'form': form})

def login_view_poll(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = authenticate(
                request, 
                email=email,
                password=password
            )

            if user is not None:
                Login(request, user)
                return redirect('home_view')
            else:
                return render(request, 'myapp/login_poll.html', {'error': 'Invalid email or password'})

    else:
        form = LoginForm()

    return render(request, 'myapp/login_poll.html', {'form': form})

def logout_view_poll(request):
    logout(request)
    return redirect('login_view_poll')

def poll_list(request):
    polls = Poll.objects.all()
    return render(request, 'myapp/poll_list.html', {'polls': polls})

def poll_detail(request, id):
    poll = Poll.objects.get(id=id)
    return render(request, 'myapp/poll_detail.html', {'poll': poll})

def vote_view(request, poll_id):
    poll = Poll.objects.get(id=poll_id)

    if request.method == "POST":
        option_id = request.POST.get('option')
        option = Option.objects.get(id=option_id)

        Vote.objects.create(
            user=request.user,
            poll=poll,
            option=option
        )

        return redirect('poll_detail', id=poll.id)

    options = Option.objects.filter(poll=poll)
    return render(request, 'myapp/vote.html', {'poll': poll, 'options': options})

def welcome_view(request):
    if request.method == "POST":
        form = Greet_form(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            email = form.cleaned_data['email']

            return HttpResponse(
                f"""
                Welcome, {name}!<br>
                Age: {age}<br>
                Email: {email}
                """
            )