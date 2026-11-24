from django.shortcuts import render, redirect
from django.http import Http404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .forms import PlanesForm
from .models import Planes

CATEGORIAS = [
    "Cultura",
    "Deporte",
    "Gastronomía",
    "Música",
    "Videojuegos",
]

PLANES = [
        {
            "id": 1,
            "nombre": "Tour a pie",
            "categoria": "Cultura",
            "descripcion": "La guía de audio es un compañero móvil conveniente para explorar "
                "la ciudad en un tiempo limitado. Esta ruta a través del histórico pueblo de Toledo "
                "debería llevar entre dos y tres horas. Un mapa GPS te guiará, "
                "destacando lugares de interés para observar, tiendas para visitar y delicias locales para probar en cafeterías cercanas.",
            "ubicacion": "Toledo",
            "fecha": "21-03-2027",
            "hora": "13:30",
            "puntuacion": 8
        },
        {
            "id": 2,
            "nombre": "Salto a tirolina",
            "categoria": "Cultura",
            "descripcion": "Cuenca es impresionante desde todos los ángulos, "
                "pero pocos viajeros tienen la oportunidad de verlo desde el cielo. "
                "Admira Cuenca desde una perspectiva completamente diferente de la doble tirolina urbana más larga de Europa.",
            "ubicacion": "Cuenca",
            "fecha": "03-10-2027",
            "hora": "17:00",
            "puntuacion": 6
        },
        {
            "id": 3,
            "nombre": "Tour en Tuk Tuk",
            "categoria": "Cultura",
            "descripcion": "Debido a la ubicación del pueblo sus calles son muy inclinadas y "
                "cuesta subir andando,utilizando el tuk tuk es una manera ecológica de hacer turismo "
                "ya que es totalmente eléctrico,además de subir sin cansarte y "
                "poder ver unas vistas inmejorables durante el trayecto.",
            "ubicacion": "Alcalá del Júcar",
            "fecha": "20-02-2027",
            "hora": "13:30",
            "puntuacion": 4
        }
    ]

def inicio(request):
    titulo = "Bienvenido a Plan&Go"
    mensaje = "Decubre nuestro catalogo de actividades. Inicia sesión para disfrutar de una experiencia personalizada."

    planes = PLANES

    total_puntuacion = 0
    for plan in planes:
        total_puntuacion += plan["puntuacion"]
    media = total_puntuacion/len(planes)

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

def categorias(request):
    categorias_con_planes = []

    for nombre_categoria in CATEGORIAS:
        planes_de_categoria = []
        for plan in PLANES:
            if plan["categoria"] == nombre_categoria:
                planes_de_categoria.append(plan)
        categorias_con_planes.append({
            "nombre": nombre_categoria,
            "planes": planes_de_categoria,
        })

    return render(request, "juegos/categorias.html", {"categorias": categorias_con_planes})

def catalogo(request):
    contexto = {
        "titulo": "Catálogo de planes",
        "planes": PLANES,
    }
    return render(request, "juegos/catalogo.html", contexto)

def zona_privada(request):
    return render(request, "juegos/zona_privada.html", {"planes": PLANES})

def crear_plan(request):
    if request.method == "POST":
        form = PlanesForm(request.POST)
        if form.is_valid():
            datos = form.cleaned_data
            nuevo_id = max((p["id"] for p in PLANES), default=0) + 1
            nuevo_plan = {
                "id": nuevo_id,
                "nombre": datos["nombre"],
                "categoria": datos["categoria"],
                "ubicacion": datos["ubicacion"],
                "fecha": datos["fecha"].strftime("%Y-%m-%d") if datos.get("fecha") else "",
                "hora": datos["hora"].strftime("%H:%M") if datos.get("hora") else "",
                "descripcion": datos["descripcion"],
                "puntuacion": datos["puntuacion"],
                "estrellas": datos["puntuacion"],
            }
            PLANES.append(nuevo_plan)
            return redirect("inicio")
    else:
        form = PlanesForm()

    return render(request, "juegos/crear_plan.html", {"titulo": "Crear plan", "form": form})

def registro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("inicio")
    else:
        form = UserCreationForm()

        return render(request, "juegos/registro.html", {"titulo": "Registrarse", "form": form})