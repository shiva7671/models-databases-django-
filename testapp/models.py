from django.db import models
class Student_Info(models.Model):
    Name=models.CharField(max_length=100)
    Age=models.IntegerField()
    Course=models.CharField(max_length=30)
    College_Name=models.CharField(max_length=200)


    def __str__(self):
        return f"{self.Name}--->{self.Course}"

