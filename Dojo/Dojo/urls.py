from django.contrib import admin
from django.urls import path,include
from cursos.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'), #ruta para la página de inicio
    path('cursos/', include('cursos.urls')),  # ruta para las vistas de cursos
]


