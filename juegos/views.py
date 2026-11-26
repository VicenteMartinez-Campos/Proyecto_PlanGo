from django.shortcuts import render, redirect
import json
from django.http import Http404, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .forms import PlanesForm
from .models import Planes

# Usuario de prueba para el login
USUARIO = {
    "Pablo321": "1234"
}

# Array categorias que pueden pertenecer los planes.
CATEGORIAS = [
    "Cultura",
    "Deporte",
    "Gastronomía",
    "Música",
    "Juegos",
]

# Array de planes.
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
    # Renderiza la página principal con los planes disponibles y su puntuación media.
    titulo = "Bienvenido a Plan&Go"
    mensaje = "Decubre nuestro catalogo de actividades. Inicia sesión para disfrutar de una experiencia personalizada."

    planes = PLANES

    # Suma las puntuaciones de todos los planes para calcular la media general
    total_puntuacion = 0
    for plan in planes:
        total_puntuacion += plan["puntuacion"]
    media = total_puntuacion/len(planes)

    # Datos enviados a la plantilla HTML
    contexto = {
        "titulo": titulo,
        "mensaje": mensaje,
        "planes": planes,
        "media": media
    }
    return render(request, 'juegos/inicio.html', contexto)

def detalle(request, pk):
    plan_encontrado = None
    # Recorre los planes en memoria hasta encontrar el que coincida con pk
    for plan in PLANES:
        if plan["id"] == pk:
            plan_encontrado = plan
            break
    # Si no existe ningún plan con ese id, devuelve una respuesta 404
    if plan_encontrado is None:
        raise Http404("El plan solicitado no existe.")
    return render(request, 'juegos/detalle.html', {"plan": plan_encontrado})

def categorias(request):
    categorias_con_planes = []
    # Recorre cada categoría definida para construir su lista de planes asociados
    for nombre_categoria in CATEGORIAS:
        planes_de_categoria = []
        # Filtra los planes en memoria que pertenecen a la categoría actual
        for plan in PLANES:
            if plan["categoria"] == nombre_categoria:
                planes_de_categoria.append(plan)
        # Guarda la categoría junto con los planes encontrados para pasarlos a la plantilla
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
    # Procesa los datos enviados al enviar el formulario
    if request.method == "POST":
        form = PlanesForm(request.POST)
        # Solo se crea el plan si todas las validaciones del formulario pasan
        if form.is_valid():
            datos = form.cleaned_data
            # Calcula un identificador incremental evitando colisiones con planes existentes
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
            # Redirige a la pagina de inicio.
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

def login(request):
    error = None
    if request.method == "POST":
        # Limpia los espacios en blanco para evitar fallos por tecleo accidental
        usuario = request.POST.get("usuario", "").strip()
        contrasena = request.POST.get("contrasena", "").strip()

        # Comprueba primero que ambos campos se han rellenado
        if not usuario or not contrasena:
            error = "Debes introducir usuario y contraseña."
        elif usuario in USUARIO and USUARIO[usuario] == contrasena:
            # Guarda el usuario activo en la sesión para recordarlo entre peticiones
            request.session["usuario_actual"] = usuario
            return redirect("inicio")
        else:
            error = "Usuario o contraseña incorrectos."

    return render(
        request, "juegos/login.html", {"titulo": "Iniciar sesión", "error": error}
    )

def encontrar_plan(pk):
    # Busca un plan por su ID
    for indice, plan in enumerate(PLANES):
        if plan["id"] == pk:
            return indice
    return None

@require_http_methods(["GET"]) # Restringe los métodos HTTP que puede recibir la función
def obtener_plan(request, pk):
    # Obtiene y devuelve un plan por su id mediante una petición GET
    indice = encontrar_plan(pk)
    # Si no se encuentra el plan, lanza el error 404
    if indice is None:
        raise Http404("El plan solicitado no existe.")

    return JsonResponse({"plan": PLANES[indice]}, status=200)

@require_http_methods(["PUT"])
@csrf_exempt  # Permite enviar PUT, PATCH o DELETE desde clientes o pruebas sin exigir token CSRF
def cambiar_datos_plan(request, pk):
    # Cambia los datos de un plan
    indice = encontrar_plan(pk)
    if indice is None:
        raise Http404("El plan solicitado no existe.")

    # Intenta decodificar el cuerpo JSON enviado en la petición
    try:
        datos = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "JSON inválido"}, status=400)

    # Verifica que estén los campos para reemplazar los datos
    campos_obligatorios = ["nombre", "categoria", "ubicacion", "puntuacion"]
    for campo in campos_obligatorios:
        if campo not in datos:
            return JsonResponse({"error": f"Falta el campo '{campo}'."}, status=400)

    # Valida que la puntuación este entre 0 y 10
    try:
        puntuacion = int(datos["puntuacion"])
        if not 0 <= puntuacion <= 10:
            return JsonResponse({"error": "La puntuación debe estar entre 0 y 10."}, status=400)
    except (ValueError, TypeError):
        return JsonResponse({"error": "La puntuación debe ser un número."}, status=400)

    # Construye el nuevo plan conservando el mismo id
    PLANES[indice] = {
        "id": pk,
        "nombre": str(datos["nombre"]).strip(),
        "categoria": str(datos["categoria"]).strip(),
        "ubicacion": str(datos["ubicacion"]).strip(),
        "fecha": str(datos.get("fecha", "")),
        "hora": str(datos.get("hora", "")),
        "descripcion": str(datos.get("descripcion", "")),
        "puntuacion": puntuacion,
    }

    return JsonResponse({"mensaje": "Datos cambiados correctamente.", "plan": PLANES[indice]}, status=200)

@require_http_methods(["PATCH"])
@csrf_exempt
def actualizar_plan(request, pk):
    # Actualiza los datos de un plan
    indice = encontrar_plan(pk)
    if indice is None:
        raise Http404("El plan solicitado no existe.")

    # Lee y decodifica el cuerpo JSON enviado en la petición
    try:
        data = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "JSON inválido"}, status=400)

    # Comprueba que el cuerpo sea un objeto JSON y no este vacío
    if not isinstance(data, dict) or not data:
        return JsonResponse({"error": "Debes enviar al menos un campo para actualizar"}, status=400)

    plan_actual = PLANES[indice]
    
    # Combina los valores existentes del plan con los nuevos campos enviados en PATCH
    campos_editables = ["nombre", "categoria", "ubicacion", "fecha", "hora", "descripcion", "puntuacion"]
    datos_combinados = {
        **{k: plan_actual.get(k) for k in campos_editables},
        **data,
    }

    # Valida la puntuación antes de guardar los cambios
    try:
        puntuacion = int(datos_combinados["puntuacion"])
        if not 0 <= puntuacion <= 10:
            return JsonResponse({"error": "La puntuación debe estar entre 0 y 10"}, status=400)
    except (ValueError, TypeError):
        return JsonResponse({"error": "La puntuación debe ser un número entero"}, status=400)

    PLANES[indice] = {
        "id": pk,
        "nombre": str(datos_combinados["nombre"]).strip(),
        "categoria": str(datos_combinados["categoria"]).strip(),
        "ubicacion": str(datos_combinados["ubicacion"]).strip(),
        "fecha": str(datos_combinados.get("fecha", "")),
        "hora": str(datos_combinados.get("hora", "")),
        "descripcion": str(datos_combinados.get("descripcion", "")),
        "puntuacion": puntuacion
    }

    return JsonResponse({"mensaje": "Plan actualizado parcialmente", "plan": PLANES[indice]}, status=200)

@require_http_methods(["DELETE"])
@csrf_exempt
def eliminar_plan(request, pk):
    # Elimina un plan por su ID
    indice = encontrar_plan(pk)
    if indice is None:
        raise Http404("El plan solicitado no existe.")

    # Obtiene y borra el elemento de la lista
    plan_eliminado = PLANES.pop(indice)

    return JsonResponse({"deleted": True, "plan": plan_eliminado}, status=200)