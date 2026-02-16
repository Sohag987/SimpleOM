from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Categoies(models.Model):
    name = models.CharField(max_length=250)
      
    class Meta:
        ordering = ('name',)
        verbose_name_plural  = 'Categories'


    def __str__(self):
        return self.name 
    


# Another model for item 

class Item(models.Model):
    cateory = models.ForeignKey(Categoies,related_name='items',on_delete=models.CASCADE)
    name = models.CharField(max_length=250)
    description = models.TextField(blank=True , null= True)
    prie = models.FloatField()
    image = models.ImageField(upload_to='item_image',blank=True,null = True)
    is_sold = models.BooleanField(default=False)
    created_by = models.ForeignKey(User,related_name='items',on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name 



# Another model for Cart 
class Cart(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Item,on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
    quantity = models.IntegerField(default=1)

    class Meta:
        verbose_name_plural = 'Cart'

    def __str__(self):
        return self.product.name 

    



