from django.shortcuts import render

from .models import Product, Customer
from django.core.exceptions import ObjectDoesNotExist
from django.db.models import Q, F, Value, Func, ExpressionWrapper
from django.db.models.aggregate import Count, Avg, Min, Max, Sum
from django.models.db import transaction
from django.db import connection
def get_products(request):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM store_products")
        products = cursor.fetchall()
    try:
        # products = Product.objects.get(pk=1)
        # products = Product.objects.filter(price__gt=20)
        # products = Product.objects.filter(Q(price__gt=20) | Q(title__icontains='book'))
        products = Product.objects.prefetch_related('customer').all()
        products = Product.objects.defer("description")
        discounted_price = ExpressionWrapper(F('price') * 0.9, output_field=DecimalField())
        products = Product.objects.annotate(discounted_price=discounted_price)
        Product.objects.filter(pk=1).update(price=F('price') * 1.1)
        Product.objects.filter(pk=1).delete()
    except ObjectDoesNotExist:
        pass
    return render(request, 'products.html', {'products': products})