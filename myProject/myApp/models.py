from django.db import models

class StudentClass(models.Model):
    Name=models.CharField(max_length=100,null=True)
    City=models.CharField(max_length=100,null=True)
    DOB=models.DateField(null=True)
    Details=models.TextField(null=True)
    Profile_Pic=models.ImageField(null=True)

def __str__(self):
    return self.Name


