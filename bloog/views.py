from rest_framework import viewsets, filters, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):
    """
    Mahsulotlar bilan ishlash uchun ViewSet.
    Bu yerda ko'rish, yaratish, tahrirlash va o'chirish amallari bajariladi.
    """
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    # Filtr va Search sozlamalari
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'region']
    search_fields = ['title', 'description']
    ordering_fields = ['price', 'created_at']

    # --- SWAGGER CUSTOMIZATION ---

    @swagger_auto_schema(
        operation_summary="Mahsulotlar ro'yxati",
        operation_description="Barcha mahsulotlarni ko'rish va turli filtrlar (kategoriya, hudud) orqali saralash.",
        responses={200: ProductSerializer(many=True)}
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Yangi mahsulot yaratish",
        operation_description="Faqat login qilgan foydalanuvchilar e'lon bera oladi. 'author' maydoni avtomatik to'ldiriladi.",
        request_body=ProductSerializer,
        responses={
            201: ProductSerializer(),
            401: "Avtorizatsiyadan o'tilmagan",
            400: "Ma'lumotlar xato to'ldirilgan"
        }
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @swagger_auto_schema(
        operation_summary="Mahsulotni o'chirish",
        operation_description="Faqat mahsulot egasi o'z e'lonini o'chira oladi.",
        responses={204: "Muvaffaqiyatli o'chirildi", 403: "Ruxsat berilmagan"}
    )
    def destroy(self, request, *args, **kwargs):
        product = self.get_object()
        if product.author != request.user:
            return Response(
                {"detail": "Siz boshqalarning mahsulotini o'chira olmaysiz!"},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)

    # --- CUSTOM ACTION ---

    @swagger_auto_schema(
        method='get',
        operation_summary="Eng qimmat mahsulotlar",
        operation_description="Tizimdagi eng yuqori narxli 5 ta mahsulotni qaytaradi.",
        responses={200: ProductSerializer(many=True)}
    )
    @action(detail=False, methods=['get'])
    def top_rated(self, request, version=None):
        top_products = Product.objects.all().order_by('-price')[:5]
        serializer = self.get_serializer(top_products, many=True)
        return Response(serializer.data)

    def perform_create(self, serializer):
        # Mahsulot yaratilayotganda tokendan foydalanuvchini olib, authorga biriktiradi
        serializer.save(author=self.request.user)


class CategoryViewSet(viewsets.ModelViewSet):
    """
    Kategoriyalar bilan ishlash uchun ViewSet.
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    @swagger_auto_schema(operation_summary="Barcha kategoriyalar ro'yxati")
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)