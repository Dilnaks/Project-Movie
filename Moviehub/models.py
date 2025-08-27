from django.db import models

# Create your models here.
class Category(models.Model):
    name= models.CharField(max_length=200, null=True)

    def __str__(self):
        return '{}'.format(self.name)

class Movie(models.Model):
    title= models.CharField(max_length=200)
    description = models.TextField()
    release_date= models.DateField()
    actors = models.CharField(max_length=300,)
    rating = models.DecimalField(max_digits=3, decimal_places=1, null=True)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return '{}'.format(self.title)

class UserProfile(models.Model):
    username=models.CharField(max_length=200)
    firstname = models.CharField(max_length=200)
    lastname = models.CharField(max_length=200)
    email = models.EmailField(max_length=200)
    password = models.CharField(max_length=200)
    confirm_password = models.CharField(max_length=128)

    def __str__(self):
        return '{}'.format(self.username)

