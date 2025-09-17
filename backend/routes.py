from flask import Blueprint, request, jsonify
from models import db, Empleado, Area, Oficina

main = Blueprint('main', __name__)

#----------------------------------------------------
# CRUD para Áreas
#----------------------------------------------------

@main.route('/areas', methods=['POST'])
def create_area():
    """Crea una nueva área."""
    try:
        data = request.get_json()
        new_area = Area(nombre=data['nombre'])
        db.session.add(new_area)
        db.session.commit()
        return jsonify({"mensaje": "Área creada con éxito", "id": new_area.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@main.route('/areas', methods=['GET'])
def get_areas():
    """Obtiene todas las áreas."""
    areas = Area.query.all()
    areas_list = [{"id": area.id, "nombre": area.nombre} for area in areas]
    return jsonify(areas_list)

@main.route('/areas/<int:id>', methods=['GET'])
def get_area(id):
    """Obtiene un área por su ID."""
    area = Area.query.get_or_404(id)
    return jsonify({"id": area.id, "nombre": area.nombre})

@main.route('/areas/<int:id>', methods=['PUT'])
def update_area(id):
    """Actualiza un área existente."""
    try:
        area = Area.query.get_or_404(id)
        data = request.get_json()
        area.nombre = data['nombre']
        db.session.commit()
        return jsonify({"mensaje": "Área actualizada con éxito"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@main.route('/areas/<int:id>', methods=['DELETE'])
def delete_area(id):
    """Elimina un área."""
    try:
        area = Area.query.get_or_404(id)
        db.session.delete(area)
        db.session.commit()
        return jsonify({"mensaje": "Área eliminada con éxito"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

#----------------------------------------------------
# CRUD para Oficinas
#----------------------------------------------------

@main.route('/oficinas', methods=['POST'])
def create_oficina():
    """Crea una nueva oficina."""
    try:
        data = request.get_json()
        new_oficina = Oficina(codigo=data['codigo'], area_id=data['area_id'])
        db.session.add(new_oficina)
        db.session.commit()
        return jsonify({"mensaje": "Oficina creada con éxito", "id": new_oficina.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@main.route('/oficinas', methods=['GET'])
def get_oficinas():
    """Obtiene todas las oficinas."""
    oficinas = Oficina.query.all()
    oficinas_list = [{"id": ofi.id, "codigo": ofi.codigo, "area_id": ofi.area_id} for ofi in oficinas]
    return jsonify(oficinas_list)

@main.route('/oficinas/<int:id>', methods=['PUT'])
def update_oficina(id):
    """Actualiza una oficina existente."""
    try:
        oficina = Oficina.query.get_or_404(id)
        data = request.get_json()
        oficina.codigo = data['codigo']
        oficina.area_id = data['area_id']
        db.session.commit()
        return jsonify({"mensaje": "Oficina actualizada con éxito"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@main.route('/oficinas/<int:id>', methods=['DELETE'])
def delete_oficina(id):
    """Elimina una oficina."""
    try:
        oficina = Oficina.query.get_or_404(id)
        db.session.delete(oficina)
        db.session.commit()
        return jsonify({"mensaje": "Oficina eliminada con éxito"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

#----------------------------------------------------
# CRUD para Empleados
#----------------------------------------------------

@main.route('/empleados', methods=['POST'])
def create_empleado():
    """Crea un nuevo empleado."""
    try:
        data = request.get_json()
        new_empleado = Empleado(
            documento_identificacion=data['documento_identificacion'],
            tipo_empleado=data['tipo_empleado'],
            area_id=data['area_id'],
            oficina_id=data['oficina_id'],
            tipo_profesor=data.get('tipo_profesor')
        )
        db.session.add(new_empleado)
        db.session.commit()
        return jsonify({"mensaje": "Empleado creado con éxito", "id": new_empleado.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

@main.route('/empleados', methods=['GET'])
def get_empleados():
    """Obtiene todos los empleados con sus relaciones."""
    empleados = Empleado.query.all()
    empleados_list = [
        {
            "id": emp.id,
            "documento_identificacion": emp.documento_identificacion,
            "tipo_empleado": emp.tipo_empleado,
            "area_id": emp.area_id,
            "oficina_id": emp.oficina_id,
            "tipo_profesor": emp.tipo_profesor,
            "area_nombre": emp.area.nombre if emp.area else None,
            "oficina_codigo": emp.oficina.codigo if emp.oficina else None
        }
        for emp in empleados
    ]
    return jsonify(empleados_list)
    
@main.route('/empleados/<int:id>', methods=['PUT'])
def update_empleado(id):
    """Actualiza un empleado existente."""
    try:
        empleado = Empleado.query.get_or_404(id)
        data = request.get_json()
        empleado.documento_identificacion = data['documento_identificacion']
        empleado.tipo_empleado = data['tipo_empleado']
        empleado.area_id = data['area_id']
        empleado.oficina_id = data['oficina_id']
        empleado.tipo_profesor = data.get('tipo_profesor')
        db.session.commit()
        return jsonify({"mensaje": "Empleado actualizado con éxito"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400
        
@main.route('/empleados/<int:id>', methods=['DELETE'])
def delete_empleado(id):
    """Elimina un empleado."""
    try:
        empleado = Empleado.query.get_or_404(id)
        db.session.delete(empleado)
        db.session.commit()
        return jsonify({"mensaje": "Empleado eliminado con éxito"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

#----------------------------------------------------
# Reporte (Punto 3)
#----------------------------------------------------

@main.route('/reporte/areas-empleados', methods=['GET'])
def reporte_areas_empleados():
    areas = Area.query.all()
    reporte = []
    
    for area in areas:
        empleados_en_area = []
        for empleado in area.empleados:
            empleados_en_area.append({
                'id': empleado.id,
                'documento_identificacion': empleado.documento_identificacion,
                'tipo_empleado': empleado.tipo_empleado,
                'oficina_codigo': empleado.oficina.codigo if empleado.oficina else None,
                'tipo_profesor': empleado.tipo_profesor,
            })
        
        reporte.append({
            'id': area.id,
            'nombre': area.nombre,
            'empleados': empleados_en_area
        })
        
    return jsonify(reporte)