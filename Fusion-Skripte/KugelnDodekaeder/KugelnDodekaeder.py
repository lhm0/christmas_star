import math
import traceback
from itertools import product

import adsk.core
import adsk.fusion


GOLDEN_RATIO = (1 + math.sqrt(5)) / 2
Point = adsk.core.Point3D.create
Value = adsk.core.ValueInput


def create_sphere(component, radius_parameter, initial_cm):
    sketch = component.sketches.add(component.xYConstructionPlane)
    sketch.name = 'Halbkreis für ' + radius_parameter
    arc = sketch.sketchCurves.sketchArcs.addByCenterStartSweep(
        Point(0, 0, 0), Point(initial_cm, 0, 0), math.pi
    )
    diameter = sketch.sketchCurves.sketchLines.addByTwoPoints(
        arc.startSketchPoint, arc.endSketchPoint
    )
    constraints = sketch.geometricConstraints
    constraints.addCoincident(arc.centerSketchPoint, sketch.originPoint)
    constraints.addHorizontal(diameter)
    constraints.addCoincident(arc.centerSketchPoint, diameter)
    dimension = sketch.sketchDimensions.addRadialDimension(
        arc, Point(initial_cm, initial_cm, 0)
    )
    dimension.parameter.expression = radius_parameter

    revolves = component.features.revolveFeatures
    revolve_input = revolves.createInput(
        sketch.profiles.item(0), diameter,
        adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    )
    revolve_input.setAngleExtent(False, Value.createByString('360 deg'))
    revolve = revolves.add(revolve_input)
    revolve.name = 'Kugel – ' + radius_parameter
    revolve.bodies.item(0).name = 'Kugel – ' + radius_parameter
    sketch.isVisible = False


def create_points(component, directions, radius_parameter, prefix):
    planes = component.constructionPlanes
    points = component.constructionPoints
    references = (
        component.yZConstructionPlane,
        component.xZConstructionPlane,
        component.xYConstructionPlane,
    )
    offsets = {}
    for number, direction in enumerate(directions, 1):
        norm = math.sqrt(sum(coordinate ** 2 for coordinate in direction))
        intersection = []
        for axis, coordinate in enumerate(direction):
            reference = references[axis]
            if coordinate == 0:
                intersection.append(reference)
                continue
            key = (axis, coordinate)
            if key not in offsets:
                normal = reference.geometry.normal
                sign = (normal.x, normal.y, normal.z)[axis]
                expression = f'{radius_parameter} * {coordinate * sign / norm:.16g}'
                plane_input = planes.createInput()
                plane_input.setByOffset(reference, Value.createByString(expression))
                plane = planes.add(plane_input)
                plane.name = f'Hilfsebene {"XYZ"[axis]} {coordinate:+.3f}'
                plane.isLightBulbOn = False
                offsets[key] = plane
            intersection.append(offsets[key])
        point_input = points.createInput()
        point_input.setByThreePlanes(*intersection)
        point = points.add(point_input)
        point.name = f'{prefix} {number:02d}'
        point.isLightBulbOn = True


def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType
        root = design.rootComponent

        g = GOLDEN_RATIO
        vertices = list(product((-1, 1), repeat=3))
        centers = []
        for a, b in product((-1, 1), repeat=2):
            vertices.extend([(0, a/g, b*g), (a/g, b*g, 0), (a*g, 0, b/g)])
            centers.extend([(0, a*g, b), (a, 0, b*g), (a*g, b, 0)])

        for name, parameter, radius_mm, directions, prefix in (
            ('Kugel 1 – Eckpunkte', 'Radius1', 1, vertices, 'Eckpunkt'),
            ('Kugel 2 – Flächenmittelpunkte', 'Radius2', 2, centers, 'Flächenmittelpunkt'),
        ):
            design.userParameters.add(
                parameter, Value.createByString(f'{radius_mm} mm'), 'mm', name
            )
            create_sphere(root, parameter, radius_mm / 10)
            create_points(root, directions, parameter, prefix)

        root.bRepBodies.item(1).isLightBulbOn = False
        app.activeViewport.fit()
    except Exception:
        ui.messageBox(traceback.format_exc(), 'KugelnDodekaeder')
