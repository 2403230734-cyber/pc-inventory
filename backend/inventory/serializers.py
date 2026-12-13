from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from decimal import Decimal
from .models import Producto, Proveedor, Categoria
class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = ['id','nombre','ciudad']
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id','nombre']
class ProductoSerializer(serializers.ModelSerializer):
    proveedor = ProveedorSerializer(read_only=True)
    categorias = CategoriaSerializer(many=True, read_only=True)
    proveedor_id = serializers.PrimaryKeyRelatedField(source='proveedor', queryset=Proveedor.objects.all(), write_only=True)
    categoria_ids = serializers.PrimaryKeyRelatedField(source='categorias', queryset=Categoria.objects.all(), many=True, allow_empty=False, write_only=True)
    precio = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=Decimal('0'))
    class Meta:
        model = Producto
        fields = ['id','nombre','descripcion','precio','stock','proveedor','categorias','proveedor_id','categoria_ids']
class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8, validators=[validate_password])
    class Meta:
        model = User
        fields = ['id','username','email','password']
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
