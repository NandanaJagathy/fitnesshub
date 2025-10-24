from email.policy import default

from django.db import models
from django.contrib.auth.models import AbstractUser,User
from django.conf import settings
from django.utils import timezone





class Register(models.Model):
    name = models.CharField(max_length=100,default='User')
    email = models.EmailField(max_length=200, unique=True)  # Email should be unique
    password = models.CharField(max_length=200,null=False)  # Password field
    role = models.CharField(
        max_length=50,
        choices=[('trainer', 'Trainer'), ('gymgoer', 'GymGoer')],
        default='gymgoer'  # Default role is 'gymgoer'
    )
    image = models.ImageField(upload_to='profile/', null=True, blank=True)



    def __str__(self):
        return self.name  # Display the username when querying the model

    class Meta:
        db_table = 'register'  # Optional: specify the database table name




    class Meta:
        db_table = 'register'

from django.db import models

# Define the UserProfile model
class UserProfile(models.Model):
    # Basic user details
    user = models.OneToOneField(User, on_delete=models.CASCADE,null=True, blank=True)
    name = models.CharField(max_length=150,unique=True)
    age = models.IntegerField()
    weight = models.FloatField()
    sex = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    fitness_goal = models.CharField(max_length=50)




class Review(models.Model):
    username = models.CharField(max_length=255,default=0,null=False)
    rating = models.IntegerField()
    comment = models.TextField()




class Workout(models.Model):

    sets = models.PositiveIntegerField()
    reps = models.PositiveIntegerField()
    weight = models.PositiveIntegerField()




class Announcement(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=100)  # or use ForeignKey to User if needed
    type = models.CharField(max_length=50, choices=[('Event', 'Event'), ('News', 'News'), ('Update', 'Update')], default='News')

class MonthlyWorkoutSummary(models.Model):
        user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)  # Link to UserProfile
        age = models.PositiveIntegerField()
        fitness_goal = models.CharField(max_length=50)
        start_weight = models.FloatField()
        end_weight = models.FloatField()
        completed = models.BooleanField(default=False)
        special_needs = models.TextField(blank=True, null=True)
        month = models.CharField(max_length=50)

@property
def weight_change(self):
        if self.start_weight and self.end_weight:
            return round(self.end_weight - self.start_weight, 2)
        return 0

class DietProgress(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    week = models.PositiveIntegerField()
    meals_summary = models.TextField()
    fruit_veggie_intake = models.CharField(max_length=100)
    protein_intake = models.CharField(max_length=100)
    water_intake = models.CharField(max_length=100)
    completed = models.BooleanField(default=False)
    notes = models.TextField(blank=True, null=True)





