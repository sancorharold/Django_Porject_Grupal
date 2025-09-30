
from django.shortcuts import get_object_or_404, redirect, render, HttpResponse, HttpResponseRedirect
from django import forms
from .models import Empleado, Nomina

# Formulario para Empleado
class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['cedula', 'nombres', 'apellidos', 'cargo', 'sueldo']

# Crear empleado
def empleado_create(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('empleados_list')
    else:
        form = EmpleadoForm()
        return render(request, "nomina/empleado_form.html", {'form': form})
        #return HttpResponse("Empleado creado exitosamente.")


# Editar empleado
def empleado_edit(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == "POST":
        formulario = EmpleadoForm(request.POST, instance=empleado)
        if formulario.is_valid():
            formulario.save()
            return redirect('empleados_list')
    else:
        formulario = EmpleadoForm(instance=empleado)

    return render(request, 'nomina/empleado_edit.html', {"form": formulario})


# Eliminar empleado
def empleado_delete(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        return redirect('empleados_list')
    return render(request, 'nomina/empleado_confirm_delete.html', {'empleado': empleado})
def index(request):
    return render(request, "nomina/index.html")
from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Empleado, Nomina
from django.db.models import Avg, Sum


def empleados_list(request):
    empleados = Empleado.objects.all().order_by("apellidos")
    paginator = Paginator(empleados, 5)  # 5 empleados por página
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "nomina/empleados_list.html", {"page_obj": page_obj})

def nominas_list(request):
    nominas = Nomina.objects.all().order_by("-aniomes")
    paginator = Paginator(nominas, 5)  # 5 nóminas por página
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "nomina/nominas_list.html", {"page_obj": page_obj})

def estadisticas(request):
    total_empleados = Empleado.objects.count()
    ultima_nomina = Nomina.objects.order_by("-aniomes").first()
    total_neto = ultima_nomina.total_neto if ultima_nomina else 0
    promedio_sueldos = Empleado.objects.aggregate(promedio=Avg("sueldo"))["promedio"] or 0

    return render(request, "nomina/estadisticas.html", {
        "total_empleados": total_empleados,
        "total_neto": total_neto,
        "promedio_sueldos": promedio_sueldos,
    })