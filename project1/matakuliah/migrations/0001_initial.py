# Generated migration for Matakuliah models

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('dosen', '0002_initial'),
        ('mahasiswa', '0003_remove_mahasiswa_no_handphone_mahasiswa_nomor_hp'),
    ]

    operations = [
        migrations.CreateModel(
            name='Matakuliah',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nama_mk', models.CharField(max_length=150, verbose_name='Nama Matakuliah')),
                ('kode_mk', models.CharField(max_length=30, unique=True, verbose_name='Kode Matakuliah')),
                ('sks', models.IntegerField(verbose_name='SKS (Satuan Kredit Semester)')),
                ('semester', models.IntegerField(verbose_name='Semester')),
                ('dosen_mk', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='dosen.dosen', verbose_name='Dosen')),
            ],
            options={
                'verbose_name': 'Matakuliah',
                'verbose_name_plural': 'Matakuliah',
                'db_table': 'matakuliah',
                'ordering': ['kode_mk'],
            },
        ),
        migrations.CreateModel(
            name='MatakuliahMahasiswa',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nilai', models.CharField(blank=True, max_length=2, null=True, verbose_name='Nilai')),
                ('matakuliah', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='mahasiswa_set', to='matakuliah.matakuliah')),
                ('mahasiswa', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='matakuliah_set', to='mahasiswa.mahasiswa')),
            ],
            options={
                'verbose_name': 'Mahasiswa dalam Matakuliah',
                'verbose_name_plural': 'Mahasiswa dalam Matakuliah',
                'db_table': 'matakuliah_mahasiswa',
                'unique_together': {('matakuliah', 'mahasiswa')},
            },
        ),
    ]
