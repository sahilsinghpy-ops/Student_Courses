from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Category(models.Model):
    name=models.CharField(max_length=200)
    def __str__(self):
        return self.name
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    teacher = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)


class Section(models.Model):
    title=models.CharField(max_length=200)
    course=models.ForeignKey(Course, on_delete=models.CASCADE)

class Lesson(models.Model):
    title=models.CharField(max_length=200)
    video_url=models.URLField()
    section=models.ForeignKey(Section, on_delete=models.CASCADE)



class Review(models.Model):
    student = models.ForeignKey("users.User", on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField()  # 1–5
    comment = models.TextField()
