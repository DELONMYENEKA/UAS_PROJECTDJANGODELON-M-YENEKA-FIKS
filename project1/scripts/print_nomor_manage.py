from mahasiswa.models import Mahasiswa

qs = Mahasiswa.objects.all()
print('Total:', qs.count())
non_empty = qs.exclude(nomor_hp__isnull=True).exclude(nomor_hp__exact='')
print('Non-empty nomor_hp count:', non_empty.count())
print('First 20 entries:')
for m in qs[:20]:
    print(m.id, m.nama, repr(m.nomor_hp))
