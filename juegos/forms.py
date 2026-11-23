from django import forms
from .models import Planes

class PlanesForm(forms.ModelForm):
    class Meta:
        model = Planes
        fields = ["nombre", "categoria", "descripcion", 
                  "ubicacion", "fecha", "hora", "puntuacion"]
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 4}),
            "fecha": forms.DateInput(attrs={"type": "date"}),
            "hora": forms.TimeInput(attrs={"type": "time"}),
            "puntuacion": forms.NumberInput(attrs={"min": 0, "max": 10}),
        }

    def clean_puntuacion(self):
        puntuacion = self.cleaned_data["puntuacion"]
        if not 0 <= puntuacion <= 10:
            raise forms.ValidationError("la puntuación debe estar entre 0 t 10.")
        return puntuacion