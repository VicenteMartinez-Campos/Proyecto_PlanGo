from django.shortcuts import render

def inicio(request):
    titulo = "Bienvenido a Plan&Go"
    mensaje = "Decubre nuestro catalogo de actividades."

    planes = [
        {
            "id": 1,
            "nombre": "Tour a pie",
            "fecha": "21-03-2027",
            "hora": "13:30",
            "estrellas": 5
        },
        {
            "id": 2,
            "nombre": "Salto a tirolina",
            "fecha": "03-10-2027",
            "hora": "17:00",
            "estrellas": 4
        },
        {
            "id": 3,
            "nombre": "Tour en Tuk Tuk",
            "fecha": "20-02-2027",
            "hora": "13:30",
            "estrellas": 3
        }
    ]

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