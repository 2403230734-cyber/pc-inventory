from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Proveedor, Categoria
class InventoryTests(APITestCase):
    def test_full_flow(self):
        p=Proveedor.objects.create(nombre='Proveedor',ciudad='Tijuana')
        c=Categoria.objects.create(nombre='CPU')
        d=Categoria.objects.create(nombre='Gaming')
        credentials={'username':'testuser','password':'Testing!2026strong'}
        self.assertEqual(self.client.post('/api/registro/',credentials,format='json').status_code,201)
        tokens=self.client.post('/api/token/',credentials,format='json').data
        self.client.credentials(HTTP_AUTHORIZATION='Bearer '+tokens['access'])
        self.assertEqual(self.client.get('/api/perfil/').status_code,200)
        payload={'nombre':'CPU','descripcion':'Prueba','precio':'500.00','stock':2,'proveedor_id':p.id,'categoria_ids':[c.id,d.id]}
        res=self.client.post('/api/productos-catalogo/',payload,format='json')
        self.assertEqual(res.status_code,201,res.data)
        url=f"/api/productos-catalogo/{res.data['id']}/"
        self.assertEqual(len(self.client.get('/api/productos-catalogo/?ciudad=Tijuana&precio_max=600&stock=si').data),1)
        self.assertEqual(len(self.client.get('/api/productos-catalogo/?precio_max=1').data),0)
        payload['stock']=3
        self.assertEqual(self.client.put(url,payload,format='json').status_code,200)
        self.assertEqual(self.client.get(url).data['stock'],3)
        self.assertEqual(self.client.delete(url).status_code,204)
        self.assertEqual(self.client.post('/api/logout/',{'refresh':tokens['refresh']},format='json').status_code,204)
        self.assertEqual(self.client.post('/api/token/refresh/',{'refresh':tokens['refresh']},format='json').status_code,401)
        self.client.credentials()
        self.assertEqual(self.client.get('/api/productos-catalogo/').status_code,401)
