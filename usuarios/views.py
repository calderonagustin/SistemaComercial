from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from .models import Empleado
from .forms import EmpleadoForm

def empleado_list(request):
    # 1. Capturamos lo que el usuario escribe en el cuadrito de búsqueda
    busqueda = request.GET.get('buscar', '') 
    
    # 2. Si el usuario escribió algo, filtramos por Nombre, Apellido o DNI
    if busqueda:
        # El __icontains busca coincidencias parciales sin importar mayúsculas/minúsculas
        empleados = Empleado.objects.filter(
            nombre__icontains=busqueda
        ) | Empleado.objects.filter(
            apellido__icontains=busqueda
        ) | Empleado.objects.filter(
            dni__icontains=busqueda
        )
    else:
        # Si no buscó nada, traemos todos como antes
        empleados = Empleado.objects.all()
        
    # 3. Pasamos los empleados y el texto buscado al HTML
    return render(request, 'usuarios/empleado_list.html', {
        'empleados': empleados,
        'busqueda': busqueda
    })

def empleado_create(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Empleado registrado con éxito!') # <-- Mensaje de éxito
            return redirect('empleado_list')
    else:
        form = EmpleadoForm()
    return render(request, 'usuarios/empleado_form.html', {'form': form, 'accion': 'Crear'})

def empleado_update(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            # ---> AGREGÁ ESTA LÍNEA DE ABAJO:
            messages.success(request, '¡Empleado actualizado con éxito!')
            return redirect('empleado_list')
    else:
        form = EmpleadoForm(instance=empleado)
    return render(request, 'usuarios/empleado_form.html', {'form': form, 'accion': 'Editar'})

def empleado_delete(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        return redirect('empleado_list')
    return render(request, 'usuarios/empleado_confirm_delete.html', {'empleado': empleado})