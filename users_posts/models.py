from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # AbstractUser already provides first_name, last_name, email, password, username
    pass

class Post(models.Model):
    # Using db_constraint=False to ensure the relation is kept only at the application/model layer
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_constraint=False)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Post by {self.user.username}"
