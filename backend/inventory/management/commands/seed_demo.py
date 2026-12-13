from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from inventory.models import Categoria, Proveedor, Producto
class Command(BaseCommand):
    help = 'Carga catálogos y datos de demostración locales'
    def handle(self,*args,**kwargs):
        u, created = User.objects.get_or_create(username='demo',defaults={'email':'demo@example.com'})
        if created:
            u.set_password('PcDemo2026!'); u.save()
        cats = {n:Categoria.objects.get_or_create(nombre=n)[0] for n in ['Procesadores','Memoria','Gráficos','Almacenamiento','Gaming']}
        p1,_=Proveedor.objects.get_or_create(nombre='Hardware Norte',ciudad='Tijuana')
        p2,_=Proveedor.objects.get_or_create(nombre='Componentes MX',ciudad='Mexicali')
        for n,d,pr,s,p,c in [('Ryzen 5 7600','Procesador de seis núcleos',3899,8,p1,['Procesadores','Gaming']),('DDR5 32 GB','Kit de memoria 2 x 16 GB',1699,12,p2,['Memoria']),('GeForce RTX 4060','Tarjeta gráfica de 8 GB',6499,4,p1,['Gráficos','Gaming']),('SSD NVMe 1 TB','Unidad de almacenamiento M.2',1299,0,p2,['Almacenamiento'])]:
            obj,new=Producto.objects.get_or_create(propietario=u,nombre=n,defaults={'descripcion':d,'precio':pr,'stock':s,'proveedor':p})
            if new: obj.categorias.set([cats[x] for x in c])
        self.stdout.write(self.style.SUCCESS('Catálogos listos. Usuario demo (contraseña inicial: PcDemo2026!)'))
