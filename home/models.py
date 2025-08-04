from django.db import models

class Color(models.Model):
    color_name = models.CharField(max_length=100)

    def __str__(self) -> str:
        return self.color_name
# Create your models here.
class Person(models.Model):
        color = models.ForeignKey(Color, null=True, blank=True, on_delete=models.CASCADE)#Person has a foreign key to Color, meaning each person can be associated with a color.
        #on_delete=models.CASCADE means if the referenced Color is deleted, any linked Person is also deleted.
        name = models.CharField(max_length=100)
        age=models.IntegerField()