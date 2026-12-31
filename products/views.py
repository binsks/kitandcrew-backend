from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from rest_framework import status
from rest_framework.permissions import IsAdminUser

# Create your views here.
@api_view(['GET','POST'])
def product_list(request):
    if request.method=='GET':
        products=Product.objects.all()
        serializer=ProductSerializer(products,many=True)
        return Response(serializer.data)
    elif request.method=='POST':
        if not IsAdminUser().has_permission(request, None):
            return Response({"error": "You do not have permission to perform this action."}, status=status.HTTP_403_FORBIDDEN)
        serializer=ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH','DELETE'])
def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    if request.method in ['PUT','PATCH','DELETE']:
        if not IsAdminUser().has_permission(request,None):
            return Response({"error":"Admin access required"},
                            status=status.HTTP_403_FORBIDDEN)
    
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PATCH':
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    
@api_view(['GET', 'PATCH'])
def stock_management(request, pk=None):

    # Only admin users can manage stock
    if not IsAdminUser().has_permission(request, None):
        return Response(
            {"error": "Admin access required"},
            status=status.HTTP_403_FORBIDDEN
        )

    # View all product stock
    if request.method == 'GET':
        products = Product.objects.all().values(
            'id', 'name', 'stock'
        )

        stock_data = []

        for product in products:
            if product['stock'] == 0:
                stock_status = "Out of Stock"
            elif product['stock'] <= 5:
                stock_status = "Low Stock"
            else:
                stock_status = "In Stock"

            stock_data.append({
                **product,
                'stock_status': stock_status
            })

        return Response(stock_data)

    # Update individual product stock
    elif request.method == 'PATCH':
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        stock = request.data.get('stock')

        if type(stock) is not int or stock < 0:
            return Response(
                {"error": "Stock must be a non-negative integer"},
                status=status.HTTP_400_BAD_REQUEST
            )

        product.stock = stock
        product.save(update_fields=['stock'])

        return Response({
            "message": "Stock updated successfully",
            "product": product.name,
            "stock": product.stock
        })