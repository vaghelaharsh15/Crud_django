from django.shortcuts import render,redirect
from .models import *
from django.core.paginator import Paginator

# Create your views here.
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import render
from .models import product, category

def home(request):
    products = product.objects.all()
    categories = category.objects.all()

    paginator = Paginator(products, 1)  # 2 products per page

    page_number = request.GET.get("page", 1)

    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    # Elided page range (nice pagination UI like Google)
    show_page = paginator.get_elided_page_range(
        number=page_obj.number,
        on_each_side=1,
        on_ends=1
    )

    # Preserve other query params
    get_copy = request.GET.copy()
    if "page" in get_copy:
        del get_copy["page"]
    query_string = get_copy.urlencode()

    return render(request, "product.html", {
        "page_obj": page_obj,   # ✅ IMPORTANT
        "categories": categories,
        "show_page": show_page,
        "query_string": query_string
    })
    # products = product.objects.all()
    # categories= category.objects.all()
    # paginator=Paginator(products,2)
    # page_number=request.GET.get("page",1)
    # try:
    #     page_number=int(page_number)
    # except:
    #     page_number=1
    # show_page=paginator.get_elided_page_range(page_number,on_each_side=1,on_ends=1)
    # get_copy = request.GET.copy()
    # if "page" in get_copy:
    #     del get_copy["page"]
    # query_string = get_copy.urlencode()
    # # page_obj=paginator.get_page(page_number)
    # return render(request,"product.html",{"products":products,"query_string":query_string,"show_page":show_page})

def filtered(request):
    products = product.objects.all()
    categories = category.objects.all()

    # 🔍 Filters
    search = request.GET.get("search")
    category_id = request.GET.get("category")
    minprice = request.GET.get("minprice")
    maxprice = request.GET.get("maxprice")
    sort = request.GET.get("sort")

    if search:
        products = products.filter(name__icontains=search)

    if category_id:
        products = products.filter(category__id=category_id)

    if minprice:
        products = products.filter(price__gte=minprice)

    if maxprice:
        products = products.filter(price__lte=maxprice)

    paginator = Paginator(products, 1)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # 🔗 Keep filters in pagination links
    get_copy = request.GET.copy()
    if "page" in get_copy:
        del get_copy["page"]
    query_string = get_copy.urlencode()

    context = {
        "page_obj": page_obj,
        "categories": categories,
        "query_string": query_string
    }

    return render(request, "product.html", context)
# def filtered(request):
#     search=request.GET.get("serach")
#     filtercategory=request.GET.get("categories")
#     minprice=request.GET.get("minprice")
#     maxprice=request.GET.get("maxprice")
#     products = product.objects.all()
#     if search:
#         products= product.objects.filter(name__id=search)
#     if filtercategory:
#         products = product.objects.filter(categorry__categorry=filtercategory)
#     if minprice:
#         products = product.objects.filter(price__gt=minprice)
#     if maxprice:
#         products =product.objects.filter(price__lt=maxprice)
#     categories= category.objects.all()
    
#     context={"products":products,"categories":categories}