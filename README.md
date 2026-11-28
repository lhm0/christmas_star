# 3D-Printed Christmas Star

![Illuminated 3D-printed Christmas star](photos/title_image.png)

A scalable, lightweight 12-point Christmas star designed in Autodesk Fusion. Each point is printed separately, so it can be oriented on the build plate for the best print quality. The points are then glued onto a central support structure.

The assembled star is hollow. Its 1 mm PLA walls let light pass through, so an optional white LED inside can make the star glow. The effect depends on the PLA color and translucency.

## Design and print files

| Version | Editable Fusion model | STL parts | 3MF print project |
| --- | --- | --- | --- |
| 120 mm | [Fusion model](star_120/Christmas_star_120.f3d) | [Support structure](star_120/star.stl), [standard point](star_120/Arm1.stl), [point with opening](star_120/Arm2_hole.stl) | [3MF project](star_120/star_120.3mf) |
| 200 mm | [Fusion model](star_200/Christmas_star_200.f3d) | [Support structure](star_200/star.stl), [standard point](star_200/Arm1.stl), [point with opening](star_200/Arm2_hole.stl) | [3MF project](star_200/star_200.3mf) |

Use the editable Fusion model to adapt the dimensions. If you scale the exported parts uniformly in a slicer, the wall thickness scales too. For a custom size with 1 mm walls, make the size change in Fusion and check the wall thickness before exporting.

The [Fusion scripts and usage instructions](Fusion-Skripte/README.md) explain how to generate the dodecahedron reference geometry used to lay out the star.

## Build overview

1. Print the support structure and the individual points. Orient the points on the build plate for the finish you want on the visible faces.
2. If you want a lighted star, plan the placement of the white LED and cable before gluing the parts together.
3. Glue the points onto the support structure.

A step-by-step build guide will be published on [Instructables](https://www.instructables.com/).

## Project files

The editable Autodesk Fusion models, Python scripts, STL parts, and 3MF print projects are provided for making, adapting, and further developing the design.

## License

The Fusion models, STL files, 3MF projects, project images, and documentation
are available under [CC BY-NC 4.0](LICENSE.md). The Python scripts use the
[MIT License](Fusion-Skripte/LICENSE). The CAD models were created with
Autodesk Fusion for personal use.
