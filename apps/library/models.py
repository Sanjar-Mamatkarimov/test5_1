from django.db import models
from django.db import models

class Publisher(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=100, verbose_name="Заголовок")
    author = models.CharField(max_length=50, verbose_name="Автор")
    published_date = models.DateField(verbose_name="Опубликованная дата")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, related_name="books", verbose_name="Издатель", blank=True, null=True)

    def __str__(self):
        return self.title
