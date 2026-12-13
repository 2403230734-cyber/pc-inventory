from decimal import Decimal, InvalidOperation
from django.db.models import Q
from rest_framework import viewsets, generics, serializers, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from .models import Producto, Proveedor, Categoria
from .serializers import ProductoSerializer, ProveedorSerializer, CategoriaSerializer, RegistroSerializer
class Registro(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [AllowAny]
    authentication_classes = []
@api_view(['GET'])
def perfil(request):
    return Response({'username':request.user.username,'email':request.user.email})
@api_view(['POST'])
def logout(request):
    try:
        token = RefreshToken(request.data.get('refresh',''))
        if str(token['user_id']) != str(request.user.id):
            return Response({'detail':'Token ajeno'}, status=403)
        token.blacklist()
    except (TokenError, KeyError):
        return Response({'detail':'Token de renovación inválido'}, status=400)
    return Response(status=204)
class Proveedores(viewsets.ReadOnlyModelViewSet):
    queryset = Proveedor.objects.order_by('nombre')
    serializer_class = ProveedorSerializer
class Categorias(viewsets.ReadOnlyModelViewSet):
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer
class Productos(viewsets.ModelViewSet):
    serializer_class = ProductoSerializer
    def get_queryset(self):
        qs = Producto.objects.filter(propietario=self.request.user).select_related('proveedor').prefetch_related('categorias')
        if self.action != 'list': return qs
        p = self.request.query_params
        if p.get('buscar'): qs = qs.filter(Q(nombre__icontains=p['buscar']) | Q(descripcion__icontains=p['buscar']))
        if p.get('ciudad'): qs = qs.filter(proveedor__ciudad__iexact=p['ciudad'])
        if p.get('categoria'):
            try: qs = qs.filter(categorias__id=int(p['categoria']))
            except ValueError: raise serializers.ValidationError({'categoria':'Identificador inválido'})
        if p.get('precio_max'):
            try:
                precio = Decimal(p['precio_max'])
                if not precio.is_finite() or precio < 0: raise InvalidOperation
                qs = qs.filter(precio__lte=precio)
            except (InvalidOperation, ValueError): raise serializers.ValidationError({'precio_max':'Precio inválido'})
        if p.get('stock') == 'si': qs = qs.filter(stock__gt=0)
        if p.get('stock') == 'no': qs = qs.filter(stock=0)
        return qs.distinct()
    def perform_create(self, serializer): serializer.save(propietario=self.request.user)
