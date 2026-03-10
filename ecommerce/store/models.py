from django.db import models

# Create your models here.
class Product(models.Model):
    product_name = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    selling_price = models.IntegerField()
    old_price = models.IntegerField()
    product_image = models.ImageField(blank=True, null=True)
    rating = models.IntegerField()
    stock_status = models.CharField(max_length=100)

    class Meta:
        db_table = 'Products'

    def __str__(self):
        return f"{self.product_name}"
