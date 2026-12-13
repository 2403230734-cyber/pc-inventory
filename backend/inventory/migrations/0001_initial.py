from django.db import migrations, models
from django.conf import settings
import django.db.models.deletion
class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Categoria',fields=[('id',models.BigAutoField(primary_key=True,serialize=False)),('nombre',models.CharField(max_length=80,unique=True))]),
        migrations.CreateModel(name='Proveedor',fields=[('id',models.BigAutoField(primary_key=True,serialize=False)),('nombre',models.CharField(max_length=100)),('ciudad',models.CharField(max_length=100))]),
        migrations.CreateModel(name='Producto',fields=[('id',models.BigAutoField(primary_key=True,serialize=False)),('nombre',models.CharField(max_length=120)),('descripcion',models.TextField(blank=True)),('precio',models.DecimalField(max_digits=10,decimal_places=2)),('stock',models.PositiveIntegerField(default=0)),('propietario',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,to=settings.AUTH_USER_MODEL)),('proveedor',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to='inventory.proveedor')),('categorias',models.ManyToManyField(to='inventory.categoria'))],options={'ordering':['-id']})]
