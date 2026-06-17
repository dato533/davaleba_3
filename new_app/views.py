from django.shortcuts import render
from django.http import HttpResponse
from .models import Item

def hello_view(request):
    return render(request, 'hello_view.html')

def about_view(request):
    return render(request, 'about_view.html')

def item_detail_view(request, item_id):
    try:
        item = Item.objects.get(id = item_id)
        return HttpResponse(f'პიროვნება: {item.name}, აღწერა: {item.description}')
    except Item.DoesNotExist:
        return HttpResponse('item not found', status=404)