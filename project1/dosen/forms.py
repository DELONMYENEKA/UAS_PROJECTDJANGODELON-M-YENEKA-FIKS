from django import forms
from .models import Dosen


class DosenForm(forms.ModelForm):
    class Meta:
        model = Dosen
        fields = ['nama', 'nidn', 'fakultas', 'email', 'nomor_hp', 'alamat', 'homebase']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Lengkap'}),
            'nidn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nomor Induk Dosen Nasional'}),
            'fakultas': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Fakultas'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'nomor_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nomor HP'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Alamat', 'rows': 3}),
            'homebase': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Homebase'}),
        }
