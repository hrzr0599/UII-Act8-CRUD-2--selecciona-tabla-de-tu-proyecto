# --- START OF FILE app_empleados/views.py ---

from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado # Importamos el modelo Empleado

# 1. Página de inicio: Listar todos los empleados
def index(request):
    empleados = Empleado.objects.all() # Obtener todos los objetos Empleado
    return render(request, 'empleados/index.html', {'empleados': empleados})

# 2. Página para agregar un nuevo empleado
def agregar_empleado(request):
    if request.method == 'POST':
        # Obtener los datos del formulario POST
        nombre = request.POST['nombre']
        apellido = request.POST['apellido']
        puesto = request.POST['puesto']
        salario = request.POST['salario'] # Django lo convertirá a Decimal
        # fecha_contratacion se auto_now_add

        # Crear un nuevo objeto Empleado y guardarlo en la base de datos
        Empleado.objects.create(
            nombre=nombre,
            apellido=apellido,
            puesto=puesto,
            salario=salario
        )
        return redirect('index_empleados') # Redirigir a la página de inicio de empleados
    # Si la petición no es POST, mostrar el formulario de agregar
    return render(request, 'empleados/agregar.html')

# 3. Página para editar un empleado existente
def editar_empleado(request, id):
    # Obtener el empleado por su ID, o devolver un 404 si no existe
    # Usamos 'empleado_instance' para evitar conflicto con el nombre del modelo 'Empleado'
    empleado_instance = get_object_or_404(Empleado, id=id)

    if request.method == 'POST':
        # Actualizar los atributos del empleado con los datos del formulario
        empleado_instance.nombre = request.POST['nombre']
        empleado_instance.apellido = request.POST['apellido']
        empleado_instance.puesto = request.POST['puesto']
        empleado_instance.salario = request.POST['salario']
        # fecha_contratacion no se edita en este ejemplo

        empleado_instance.save() # Guardar los cambios en la base de datos
        return redirect('index_empleados') # Redirigir a la página de inicio

    # Si la petición no es POST, mostrar el formulario de edición con los datos actuales del empleado
    return render(request, 'empleados/editar.html', {'empleado': empleado_instance})

# 4. Página para borrar un empleado
def borrar_empleado(request, id):
    # Obtener el empleado por su ID, o devolver un 404 si no existe
    # Usamos 'empleado_instance' para evitar conflicto con el nombre del modelo 'Empleado'
    empleado_instance = get_object_or_404(Empleado, id=id)

    if request.method == 'POST':
        empleado_instance.delete() # Eliminar el objeto empleado de la base de datos
        return redirect('index_empleados') # Redirigir a la página de inicio

    # Si la petición no es POST, mostrar la página de confirmación de borrado
    return render(request, 'empleados/borrar.html', {'empleado': empleado_instance})