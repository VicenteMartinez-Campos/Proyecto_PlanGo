from django.shortcuts import render
from django.http import Http404

PLANES = [
        {
            "id": 1,
            "nombre": "Tour a pie",
            "descripcion": "La guía de audio es un compañero móvil conveniente para explorar "
                "la ciudad en un tiempo limitado. Esta ruta a través del histórico pueblo de Toledo "
                "debería llevar entre dos y tres horas. Un mapa GPS te guiará, "
                "destacando lugares de interés para observar, tiendas para visitar y delicias locales para probar en cafeterías cercanas.",
            "ubicacion": "Toledo",
            "fecha": "21-03-2027",
            "hora": "13:30",
            "estrellas": 5
        },
        {
            "id": 2,
            "nombre": "Salto a tirolina",
            "descripcion": "Cuenca es impresionante desde todos los ángulos, "
                "pero pocos viajeros tienen la oportunidad de verlo desde el cielo. "
                "Admira Cuenca desde una perspectiva completamente diferente de la doble tirolina urbana más larga de Europa.",
            "ubicacion": "Cuenca",
            "fecha": "03-10-2027",
            "hora": "17:00",
            "estrellas": 4
        },
        {
            "id": 3,
            "nombre": "Tour en Tuk Tuk",
            "descripcion": "Debido a la ubicación del pueblo sus calles son muy inclinadas y "
                "cuesta subir andando,utilizando el tuk tuk es una manera ecológica de hacer turismo "
                "ya que es totalmente eléctrico,además de subir sin cansarte y "
                "poder ver unas vistas inmejorables durante el trayecto.",
            "ubicacion": "Alcalá del Júcar",
            "fecha": "20-02-2027",
            "hora": "13:30",
            "estrellas": 3
        }
    ]

def inicio(request):
    titulo = "Bienvenido a Plan&Go"
    mensaje = "Decubre nuestro catalogo de actividades."

    planes = PLANES

    total_estrellas = 0
    for plan in planes:
        total_estrellas += plan["estrellas"]
    media = total_estrellas/len(planes)

    contexto = {
        "titulo": titulo,
        "mensaje": mensaje,
        "planes": planes,
        "media": media
    }
    return render(request, 'juegos/inicio.html', contexto)

def detalle(request, pk):
    plan_encontrado = None
    for plan in PLANES:
        if plan["id"] == pk:
            plan_encontrado = plan
            break
    if plan_encontrado is None:
        raise Http404("El plan solicitado no existe.")
    return render(request, 'juegos/detalle.html', {"plan": plan_encontrado})