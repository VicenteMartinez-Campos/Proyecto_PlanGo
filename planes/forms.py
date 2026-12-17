from django import forms
from .models import Planes, Usuarios

class PlanesForm(forms.ModelForm):
    # Formulario para crear planes.
    class Meta:
        model = Planes
        fields = ["nombre", "categoria", "descripcion", 
                  "ubicacion", "fecha", "hora", "puntuacion"]
        # Personaliza los controles HTML para mejorar la entrada de datos en el navegador
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 4}),
            "fecha": forms.DateInput(attrs={"type": "date"}),
            "hora": forms.TimeInput(attrs={"type": "time"}),
            "puntuacion": forms.NumberInput(attrs={"min": 0, "max": 10}),
        }

    def clean_puntuacion(self):
        # Valida que la puntuación esté dentro del rango permitido (0 a 10).
        puntuacion = self.cleaned_data["puntuacion"]
        if not 0 <= puntuacion <= 10:
            raise forms.ValidationError("la puntuación debe estar entre 0 t 10.")
        return puntuacion

class UsuariosForm(forms.ModelForm):
    # Formulario para registrar a los usuarios
    class Meta:
        model = Usuarios
        fields = ["nombre","fecha_nacimiento","genero", "password"]
        # Personaliza los controles HTML para mejorar la entrada de datos en el navegador
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Introduce tu nombre"}),
            "fecha_nacimiento": forms.DateInput(attrs={"type": "date"}),
            "password": forms.PasswordInput(attrs={"placeholder": "Introduce tu contraseña", "max": 8}),
        }

    def clean_nombre(self):
        # Valida que el nombre no esté vacío
        nombre = self.cleaned_data["nombre"].strip()
        if not nombre:
            raise forms.ValidationError("El nombre no puede estar vacío.")
        return nombre

    def clean_password(self):
        # Valida que la contraseña cumpla la longitud mínima
        password = self.cleaned_data["password"]
        if len(password) < 4:
            raise forms.ValidationError("La contraseña debe ser mayor a 4 caracteres.")
        return password