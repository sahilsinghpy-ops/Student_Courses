from django.db import models

class Enrollment(models.Model):
    student = models.ForeignKey(
        "users.User",      # 👈 string reference
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    course = models.ForeignKey(
        "courses.Course", # 👈 string reference
        on_delete=models.CASCADE,
        related_name="enrollments"
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['student','course']

    def __str__(self):
        return f"{self.student} → {self.course}"
class LessonProgress(models.Model):
    student = models.ForeignKey("users.User", on_delete=models.CASCADE)
    lesson = models.ForeignKey("courses.Lesson", on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ['student','lesson']
