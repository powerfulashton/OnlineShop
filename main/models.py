from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    old_price = models.PositiveIntegerField()
    category = models.CharField(max_length=100)
    image = models.URLField(max_length=500)
    description = models.TextField()
    rating = models.FloatField()
    in_stock = models.BooleanField(default=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.name