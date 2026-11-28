import math
from itertools import product

import adsk.core
import adsk.fusion


RADIUS_MM = 1.0  # Für eine Kugel mit Ø 100 mm hier 50.0 einsetzen.


def run(context):
    app = adsk.core.Application.get()
    app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    design = adsk.fusion.Design.cast(app.activeProduct)
    design.designType = adsk.fusion.DesignTypes.DirectDesignType
    component = design.rootComponent

    radius_cm = RADIUS_MM / 10.0
    origin = adsk.core.Point3D.create(0, 0, 0)
    manager = adsk.fusion.TemporaryBRepManager.get()
    sphere = component.bRepBodies.add(manager.createSphere(origin, radius_cm))
    sphere.name = "Kugel"

    g = (1 + math.sqrt(5)) / 2
    scale = radius_cm / math.sqrt(3)
    vertices = list(product((-1, 1), repeat=3))

    for a, b in product((-1, 1), repeat=2):
        vertices.extend([
            (0, a / g, b * g),
            (a / g, b * g, 0),
            (a * g, 0, b / g),
        ])

    points = component.constructionPoints
    for index, (x, y, z) in enumerate(vertices, start=1):
        location = adsk.core.Point3D.create(scale * x, scale * y, scale * z)
        point_input = points.createInput()
        if not point_input.setByPoint(location):
            raise RuntimeError(f"Eckpunkt {index} konnte nicht gesetzt werden.")
        point = points.add(point_input)
        point.name = f"Eckpunkt {index:02d}"

    app.activeViewport.fit()