from django.db import models

# Create your models here.
class Ship(models.Model):
    STATUS_CHOICES =[
        ("Active","Active"),
        ("Under-Maintenance","Under-Maintenance"),
        ("Inactive","Inactive"),
    ]
    name = models.CharField(max_length=100)
    imo_number = models.CharField(max_length=100, unique=True)
    flag = models.CharField(max_length=100)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Maintenance(models.Model):
    ship = models.ForeignKey(Ship,on_delete=models.CASCADE, related_name='maintenance')
    description = models.TextField()
    date = models.DateField()
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.ship.name}-{self.date}"