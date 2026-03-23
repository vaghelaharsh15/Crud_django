from django.db import models

# Create your models here.
class category(models.Model):
    categorry = models.CharField(max_length=20)

    def __str__(self):
        return self.categorry

class product(models.Model):
    name = models.CharField()
    description = models.TextField()
    # min_price = models.DecimalField(decimal_places=2,max_digits=8,null=True)
    # max_price = models.DecimalField(decimal_places=2,max_digits=8,null=True)
    price=models.DecimalField(decimal_places=2,max_digits=8,null=True)
    categorry= models.ForeignKey(category,on_delete=models.CASCADE)
    image=models.ImageField(upload_to="media")
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

