from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view()
def product_list(request):
    return Response('Ok')

@api_view()
def single_product(request,id):
    return Response(id)

