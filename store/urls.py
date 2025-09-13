from django.urls import path
from . import views

#url config

urlpatterns=[
    path('products/', views.product_list),
    path('products/<id>/', views.single_product)
]