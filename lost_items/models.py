from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    def __str__(self):
        return self.name

class LostItem(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    description = models.TextField()
    location = models.CharField(max_length=150)
    date = models.DateField()
    image = models.ImageField(upload_to='items/', blank=True)
    contact = models.EmailField()
    def __str__(self):
        return self.name
