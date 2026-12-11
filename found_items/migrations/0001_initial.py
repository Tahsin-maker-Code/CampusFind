from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    initial = True
    dependencies = [('lost_items', '0001_initial')]
    operations = [migrations.CreateModel(name='FoundItem', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=100)), ('description', models.TextField()), ('location', models.CharField(max_length=150)), ('date', models.DateField()), ('image', models.ImageField(blank=True, upload_to='items/')), ('contact', models.EmailField(max_length=254)), ('category', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='lost_items.category'))])]
