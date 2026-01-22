from django import forms
from .models import Mahasiswa


class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['npm', 'nama', 'email', 'nomor_hp']
        widgets = {
            'npm': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nomor Pokok Mahasiswa'}),
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Lengkap'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'nomor_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nomor HP'}),
        }
