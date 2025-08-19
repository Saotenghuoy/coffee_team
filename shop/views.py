from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import CursorPagination
from django.contrib.auth.models import User
from .models import Category, Product, Sale
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    SaleSerializer,
    UserSerializer
)


# -------------------------
# Pagination classes
# -------------------------

class CategoryPagination(CursorPagination):
    page_size = 2
    ordering = 'cate_id'


class ProductPagination(CursorPagination):
    page_size = 2
    ordering = 'p_id'


class SalePagination(CursorPagination):
    page_size = 2
    ordering = 's_id'


class UserPagination(CursorPagination):
    page_size = 2
    ordering = 'id'


# -------------------------
# ViewSets
# -------------------------

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = CategoryPagination
    # permission_classes = [IsAuthenticated]
    


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductPagination
    # permission_classes = [IsAuthenticated]


class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
    pagination_class = SalePagination
    # permission_classes = [IsAuthenticated]


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    pagination_class = UserPagination
    # permission_classes = [IsAuthenticated]
