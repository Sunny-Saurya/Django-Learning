

from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name

class SunnyDetails(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    course = models.CharField(max_length=100)
    skills = models.TextField()
    marks = models.IntegerField()

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=500)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.FloatField()
    published_year = models.IntegerField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title

class Post(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    content = models.CharField(max_length=500)
    created_at = models.DateTimeField()
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class UserProfile(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=15)
    country = models.CharField(max_length=100)
    profile_picture = models.ImageField(upload_to='profile_pictures/')
    signature = models.ImageField(upload_to='signatures/')

    def __str__(self):
        return self.username

class User(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Review(models.Model):
    rating = models.IntegerField()
    comment = models.TextField()

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"Review by {self.user.username} for {self.product.name}"

class Poll(models.Model):
    question = models.CharField(max_length=500)
    create_at = models.DateField()

    def __str__(self):
        return self.question

class Option(models.Model):
    poll = models.ForeignKey(
        Poll,
        on_delete = models.CASCADE
    )

    def __str__(self):
        return self.poll.question

class Vote(models.Model):
    user = models.ForeignKey(
        User,
        on_delete = models.CASCADE
    )

    poll = models.ForeignKey(
        Poll,
        on_delete = models.CASCADE
    )

    option = models.ForeignKey(
        Option,
        on_delete = models.CASCADE
    )

    def __str__(self):
        return self.user.username