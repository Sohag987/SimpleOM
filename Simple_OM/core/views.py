from django.shortcuts import render,redirect,get_object_or_404 
from django.contrib.auth.models import User
from django.contrib import messages 
from item.models import Categoies,Item,Cart
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator 
from django.core.mail import send_mail 

# Create your views here.

@login_required(login_url='login')
def index(request):

    items = Item.objects.filter(is_sold=False)[1:6]
    categories = Categoies.objects.all()
    return  render(request,'index.html',{'categories': categories , 'items':items})

def contact(request):
    return render(request,'contact.html')

def signup(request):
    if request.method=='POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password= request.POST.get('password1')
        confirm_password = request.POST.get('password2')


        if password!=confirm_password:
            messages.error(request,"Passwords  do not match")
            return  redirect("signup")
        
        # avoiding Integrity error 
        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already taken")
            return redirect("signup")
        
        if User.objects.filter(email=email).exists():
            messages.error(request,"Email already Exists ")
        


        user = User.objects.create_user(username=username,email=email,password=password)
        user.save()
        
        messages.success(request,"Sign up  Successful.Check your mail for conformation")

        send_mail(
            subject='Welcome to XYZ shop',
            message='Your account has successfuly created',
            from_email='sohagmondal987@gmail.com',
            recipient_list=[email],
            fail_silently=False
        )
        return redirect('login')
    
    return render(request,'signup.html')


def user_login(request):
   

   
    if request.method=='POST':
       username = request.POST.get('username')
       password = request.POST.get('password')


       user = authenticate(request,username=username,password=password)

       if user is not None:
           login(request,user)
           return redirect('index')
       
       else:
           messages.error(request,"Invalid username or password")
           return redirect('login')

    
   

    return render(request,'login.html')



def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    
    return render(request,'dashboard.html')





def view_cart(request):

    
    cart_items = Cart.objects.filter(user=request.user).select_related('product')


    return render(request,'cart.html',{'cart_items':cart_items})


def delete_from_cart(request,cart_id):
    if request.method=="POST":

        cart_item = get_object_or_404(Cart,id = cart_id, user = request.user)
        cart_item.delete()
        messages.success(request,f"{cart_item.product.name} deleted successfully")
        return redirect('cart')


def browse_the_items(request):

    query = request.GET.get('q')

    all_data = Item.objects.all()

    if query:
        all_data = all_data.filter(name__icontains =query)

        if not all_data.exists():
            messages.warning(request,"No Product Found!")
            

    paginator = Paginator(all_data,4)
    page_number = request.GET.get('page')
    final_data_for_eachpage =paginator.get_page(page_number)
    total_page = final_data_for_eachpage.paginator.num_pages 
    # print(total_page)
    page_list = [n+1 for n in range(total_page)]
  

    return render(request,'browse.html',{'final_data':final_data_for_eachpage,'page_list':page_list})










