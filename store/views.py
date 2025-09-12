from django.shortcuts import render
from .models import Product, Category

# Create your views here.

def storehome(request):
    return render(request, 'store/storehome.html', { 'title':'Welcome to Phone Company'     })

def aboutus(request):
    return render(request, 'store/aboutus.html', {'title':'About Us' })

def reviews(request):
    return render(request, 'store/reviews.html', {'title':'Reviews' })


def shop(request, category = None):
    if category:
        category = Category.objects.get(name=category)
        products = Product.objects.filter(category=category)
        return render(request, 'store/shop.html', {'products': products, 'title': category})
    else:
        products = Product.objects.all()
        return render(request, 'store/shop.html', {'products': products, 'title': 'All Phones' })




def product(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'store/product.html', {'title':product.name , 'product':product })
