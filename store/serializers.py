import collections
from dataclasses import fields
from decimal import Decimal
from math import prod
from rest_framework import serializers
from store.models import Collection, Product

class CollectionSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField(max_length=255)

class ProductSerializer(serializers.ModelSerializer):
    # id=serializers.IntegerField()
    # title=serializers.CharField(max_length=255)
    # price = serializers.DecimalField(
    #     max_digits=6,
    #     decimal_places=2, source='unit_price')
    class Meta:
        model=Product
        fields=['id', 'title','unit_price','price_with_tax','collection','inventory','slug','description']
    price_with_tax=serializers.SerializerMethodField(method_name='calculate_tax')
    # collection=serializers.PrimaryKeyRelatedField(
    #     queryset=Collection.objects.all()
    # )
    # collection=serializers.StringRelatedField()
    #for nested object
    # collection=CollectionSerializer()
    
    
    def calculate_tax(self,product:Product):
        return product.unit_price * Decimal(1.1)
    
    # def validate(self, data):
    #     if data['title'] != "furqan":  # Keep != but change the message
    #         raise serializers.ValidationError('Title must be "furqan"')
    #     return data
    