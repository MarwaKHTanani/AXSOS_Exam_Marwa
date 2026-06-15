from django.db import models
import re

# Create your models here.


class UserManager(models.Manager):
    def validator(self, postData):
        errors = {}
        first_name =postData("first_name", "").strip()
        last_name = postData("last_name", "").strip()
        email =postData("email", "").strip()
        password =postData("password", "").strip()
        EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$")

        if len(first_name) < 4:
            errors["first_name"] = "first name should be at least 4 character"

        if len(last_name) < 4:
            errors["last_name"] = "last name should be at least 4 character"

        if not EMAIL_REGEX.match(email):
            errors["email"] = "invalid email format"
        elif User.objects.filter(email=email).exists():
            errors["email"] = "email exists"
        if len(password) < 8:
            errors["password"] = "password should be at least 4 character"
        return errors


class User(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    password = models.CharField(max_length=255)
    date_of_birth = models.DateField("%Y-%m-%d")
    avatar = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects=UserManager()


class Game(models.Model):
    name = models.TextField()
    genre = models.TextChoices()
    release_date = models.DateField()
    description=models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    liked = models.ManyToManyField(User, related_name="who_likes")

