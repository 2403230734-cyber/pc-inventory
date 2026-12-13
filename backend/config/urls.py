from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from inventory import views
router = DefaultRouter()
router.register('productos-catalogo', views.Productos, basename='productos')
router.register('proveedores', views.Proveedores)
router.register('categorias', views.Categorias)
urlpatterns = [path('api/token/',TokenObtainPairView.as_view()),path('api/token/refresh/',TokenRefreshView.as_view()),path('api/registro/',views.Registro.as_view()),path('api/perfil/',views.perfil),path('api/logout/',views.logout),path('api/',include(router.urls))]
