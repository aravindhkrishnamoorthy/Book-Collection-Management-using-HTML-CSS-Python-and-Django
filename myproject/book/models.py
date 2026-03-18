from django.db import models

# Create your models here.
class Book(models.Model):
    serial_no = models.AutoField(primary_key=True)
    book_name = models.CharField(max_length=100)
    author_name = models.CharField(max_length=100)
    released_year = models.IntegerField()
    country = models.CharField(max_length=100)

