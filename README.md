# Plan&Go — Descubre planes y conecta con tu provincia
Aplicación web desarrollada con Django que permite descubrir, compartir y gestionar planes y eventos locales (conciertos, deporte, mercadillos, juegos de mesa, etc.),
ofreciendo una experiencia personalizada según el estado de sesión y los datos disponibles en la plataforma.
## Funcionalidades
**Inicio dinámico:** Mensaje adaptado al estado de sesión, planes destacados y resumen de actividades disponibles.
**Catálogo de planes:** Muestra cada plan por su categoría perteneciente.
**Detalle de un plan:** Consulta toda la información de un plan concreto.
**Zona privada:** mostrará información relacionada con el usuario que haya iniciado sesión.
**Creación de planes:** Formulario basado en ModelForm con widgets personalizados para crear nuevos eventos.
## Tecnologías usadas
### -- Python 3 y Django
### -- HTML5, CSS3 y plantillas Django
### -- SQLite 3 y sistema de sesiones de Django (request.session)
## Requisitos
* Python 3.10 o superior
* pip (gestor de paquetes de Python)
## Instalación y Ejecución
* **Instalación:**
  git clone <URL_DEL_REPOSITORIO>
  cd <NOMBRE_CARPETA_PROYECTO>
  python -m venv .venv
  .venv\Scripts\activate.ps1
  pip install django
  python manage.py migrate
* **Ejecución:**
  Ejecuta python manage.py runserver en la terminal y por esta url en tu navegador: http://127.0.0.1:8000/
## Uso
1. Explora los planes destacados, el catálogo o las categorías desde el inicio.
2. Crear nuevos planes en la página.
3. Mostrar información del usuario si has iniciado sesión.
## Estructura
