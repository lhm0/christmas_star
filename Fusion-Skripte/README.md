# Autodesk Fusion scripts for the Christmas Star

These Python scripts create the reference geometry for a 12-point Christmas star. Each script opens a new Fusion design. The reference points can be used to sketch the star's edges and build its faces.

| Script | What it creates | How to set the radius |
| --- | --- | --- |
| [Dodecaeder](Dodecaeder/) | One sphere with 20 construction points at the vertices of an inscribed regular dodecahedron. The design uses direct modeling. | Edit `RADIUS_MM` in `Dodecaeder.py` before running. The default is 1 mm. |
| [KugelnDodekaeder](KugelnDodekaeder/) | Two concentric spheres in a parametric design. The inner reference sphere carries the 20 dodecahedron vertices. The second sphere carries 12 points along the outward directions through the centers of the dodecahedron's pentagonal faces. | Open **Modify → Change Parameters** and edit `Radius1` and `Radius2` under **User Parameters**. The defaults are 1 mm and 2 mm. The associated construction points follow their spheres when the radii change. |

## Add and run a script

1. Download or clone the repository. Keep each script folder intact. The folder, its Python file, and its manifest must share the same base name.
2. In the Autodesk Fusion desktop app, open the **Design** workspace and choose **Utilities → Add-Ins → Scripts and Add-Ins**.
3. Click **+**, choose the option to add a script or add-in from your device, and select the **Dodecaeder** or **KugelnDodekaeder** folder.
4. In the script list, click **Run** next to the script. Fusion opens a new design with the generated geometry. Save it under your chosen name.

## Find and use the reference points

Expand **Construction** in the model browser to find the named points. `Eckpunkt` means vertex and `Flächenmittelpunkt` means face center. In the two-sphere design, the `Kugel – Radius2` body starts hidden so that the inner sphere is visible. Use the visibility icons under **Bodies** to show or hide the spheres while selecting points.

To connect points, start a sketch on an origin plane and enable **3D Sketch** in the Sketch Palette. Use **Create → Project/Include → Include 3D Geometry** to bring the construction points into the sketch, then snap line endpoints to those references.

[Autodesk Fusion help: Manage scripts and add-ins](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MANAGE-SCRIPTS-ADD-INS.htm)
