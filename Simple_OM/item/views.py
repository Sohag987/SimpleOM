from django.shortcuts import render,get_object_or_404,redirect 
from.models import Item,Cart
from django.contrib.auth.models import  User 
from django.contrib.auth.decorators import login_required
from django.contrib import messages 

@login_required(login_url='/login/')
def detail(request,pk):

    
   
    item = get_object_or_404(Item,pk=pk)
    related_items = Item.objects.filter(cateory = item.cateory ,is_sold = False).exclude(pk=pk)[0:3]  

    if request.method == 'POST':
    
        user = request.user
        product = item
     


        added_item = Cart.objects.create(user=user,product=item)
        added_item.save()

        messages.success(request,f"{item.name} addded Successfully")

    



    return render(request,'detail.html',{'item':item , 'related_items':related_items})