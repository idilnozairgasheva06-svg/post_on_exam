from django.db import models


class Author(models.Model):
    name=models.CharField(max_length=255)
    email=models.CharField(max_length=255, unique=True)
    bio=models.TextField(null=True, blank=True)
    avatar=models.ImageField(upload_to='media/', null=True, blank=True)

    def __str__(self):
            return self.name

class Post(models.Model):
    title=models.CharField(max_length=255)
    content=models.TextField(null=True, blank=True)
    author=models.ForeignKey(Author, on_delete=models.CASCADE, related_name='posts')
    image=models.ImageField(upload_to='media/', null=True, blank=True)

    def __str__(self):
        return self.title