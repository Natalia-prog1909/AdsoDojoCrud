from django.http import HttpResponse
from django.shortcuts import redirect, render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.urls import reverse
from .models import Curso
from .forms import CursoForm

def lista_cursos(request):
    cursos_list = Curso.objects.all().order_by('nombre')  # Queryset de cursos
    paginator = Paginator(cursos_list, 10)  # 10 cursos por página

    page = request.GET.get('page', 1)  # Número de página desde la URL
    try:
        cursos = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        cursos = paginator.page(1)

    return render(request, 'cursos/cursos_list.html', {'cursos': cursos})

# CREAR CURSO
def crear_curso(request):
    form = CursoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("cursos:lista")  

    return render(request, 'cursos/cursos_form.html', {'form': form })

# EDITAR CURSO
def editar_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    form = CursoForm(request.POST or None, instance=curso)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect ('cursos:lista')  
    return render(request, 'cursos/cursos_form.html', {'form': form})

# ELIMINAR CURSO
def eliminar_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        curso.delete()
        return redirect ('cursos:lista')  

    return render(request, 'cursos/curso_confirm_delete.html', {'curso': curso})

def inicio(request):
    """Vista para la página de inicio de Dojo."""
    context = {
        'escuela': 'Dojo',
        'descripcion': 'Escuela de karate Dojo',
    }
    return render(request, 'inicio.html', context)
