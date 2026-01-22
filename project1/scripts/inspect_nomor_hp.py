import os
import django

# set Django settings module relative to project structure
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project1.settings')
django.setup()

from mahasiswa.models import Mahasiswa

all_objs = Mahasiswa.objects.all()
print(f"Total mahasiswa: {all_objs.count()}")
count_non_null = Mahasiswa.objects.exclude(nomor_hp__isnull=True).exclude(nomor_hp__exact='').count()
print(f"Entries with non-empty nomor_hp: {count_non_null}")

for m in all_objs[:20]:
    print(m.id, m.nama, repr(m.nomor_hp))
