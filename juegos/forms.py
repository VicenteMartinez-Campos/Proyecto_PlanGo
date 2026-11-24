from django import forms
from .models import Planes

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