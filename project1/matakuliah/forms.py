from django import forms
from .models import Matakuliah, MatakuliahMahasiswa
from mahasiswa.models import Mahasiswa


class MatakuliahForm(forms.ModelForm):
    mahasiswa = forms.ModelMultipleChoiceField(
        queryset=Mahasiswa.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Mahasiswa yang Mengambil Matakuliah'
    )
    
    class Meta:
        model = Matakuliah
        fields = ['kode_mk', 'nama_mk', 'sks', 'semester', 'dosen_mk']
        widgets = {
            'kode_mk': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kode Matakuliah'}),
            'nama_mk': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Matakuliah'}),
            'sks': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'SKS', 'min': '1', 'max': '6'}),
            'semester': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Semester', 'min': '1', 'max': '8'}),
            'dosen_mk': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            # Jika editing, tampilkan mahasiswa yang sudah terdaftar
            self.fields['mahasiswa'].initial = self.instance.mahasiswa_set.all()
    
    def save(self, commit=True):
        matakuliah = super().save(commit=commit)
        if commit:
            # Clear existing mahasiswa relationships
            MatakuliahMahasiswa.objects.filter(matakuliah=matakuliah).delete()
            # Add selected mahasiswa
            mahasiswa_list = self.cleaned_data.get('mahasiswa')
            for mahasiswa in mahasiswa_list:
                MatakuliahMahasiswa.objects.create(matakuliah=matakuliah, mahasiswa=mahasiswa)
        return matakuliah


class MatakuliahMahasiswaForm(forms.ModelForm):
    class Meta:
        model = MatakuliahMahasiswa
        fields = ['mahasiswa', 'nilai']
        widgets = {
            'mahasiswa': forms.Select(attrs={'class': 'form-control'}),
            'nilai': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nilai (A, B, C, D, E)'}),
        }


class TambahMahasiswaForm(forms.Form):
    mahasiswa = forms.ModelChoiceField(
        queryset=Mahasiswa.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Pilih Mahasiswa'
    )
