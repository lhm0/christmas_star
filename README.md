# 3D-Printed Christmas Star

![Illuminated 3D-printed Christmas star](photos/title_image.png)

A scalable, lightweight Christmas star designed in Autodesk Fusion, available in 12-point and 20-point versions. Each point is printed separately, so it can be oriented on the build plate for the best print quality. The original 12-point design uses glue to attach the points to the central support structure. The snap-fit versions assemble without glue.

The assembled star is hollow. Its 1 mm PLA walls let light pass through, so an optional white LED inside can make the star glow. The effect depends on the PLA color and translucency.

## Design and print files

| Version | Editable Fusion model | STL parts | 3MF print project |
| --- | --- | --- | --- |
| 120 mm | [Fusion model](star_120/Christmas_star_120.f3d) | [Support structure](star_120/star.stl), [standard point](star_120/Arm1.stl), [point with opening](star_120/Arm2_hole.stl) | [3MF project](star_120/star_120.3mf) |
| 200 mm | [Fusion model](star_200/Christmas_star_200.f3d) | [Support structure](star_200/star.stl), [standard point](star_200/Arm1.stl), [point with opening](star_200/Arm2_hole.stl) | [3MF project](star_200/star_200.3mf) |

### Snap-fit versions

Press each printed point firmly onto its matching socket in the central support structure until it clicks into place. Final testing is still in progress, and you're welcome to try these models. You can adjust the snap-fit tolerance parameters in the editable Fusion models if the fit is too tight or too loose. Feedback on print quality, fit, and assembly is welcome.

| Version | Editable Fusion model | STL parts | 3MF print project |
| --- | --- | --- | --- |
| 12 points, 120 mm | [Fusion model](star_120_snap_fit/Christmas_star_120_snap_fit.f3d) | [Support structure](star_120_snap_fit/star_snap.stl), [standard point](star_120_snap_fit/point1.stl), [point with opening](star_120_snap_fit/point2_opening.stl) | [3MF project](star_120_snap_fit/start120_snap_fit.3mf) |
| 12 points, 200 mm | [Fusion model](star_200_snap_fit/Christmas_star_200_snap_fit.f3d) | [Support structure](star_200_snap_fit/star_snap_fit.stl), [standard point](star_200_snap_fit/point1.stl), [point with opening](star_200_snap_fit/point2_opening.stl) | [3MF project](star_200_snap_fit/star200_snap_fit.3mf) |
| 20 points, 120 mm | [Fusion model](star20_120_snap_fit/star20_120.f3d) | [Support structure](star20_120_snap_fit/star.stl), [point 1](star20_120_snap_fit/point1.stl), [point 2](star20_120_snap_fit/point2.stl) | [3MF project](star20_120_snap_fit/star20_120_snap_fit.3mf) |
| 20 points, 200 mm | [Fusion model](star20_200_snap_fit/star20_200.f3d) | [Support structure](star20_200_snap_fit/star20.stl), [point 1](star20_200_snap_fit/point20_1.stl), [point 2](star20_200_snap_fit/point20_2.stl) | [3MF project](star20_200_snap_fit/star20_200_snap_fit.3mf) |

Use the editable Fusion model to adapt the dimensions. If you scale the exported parts uniformly in a slicer, the wall thickness scales too. For a custom size with 1 mm walls, make the size change in Fusion and check the wall thickness before exporting.

The [Fusion scripts and usage instructions](Fusion-Skripte/README.md) explain how to generate the dodecahedron reference geometry used to lay out the 12-point star.

## Build overview

1. Print the support structure and the individual points. Orient the points on the build plate for the finish you want on the visible faces.
2. If you want a lighted star, plan the placement of the white LED and cable before assembling the star.
3. For the original design, glue the points onto the support structure. For a snap-fit version, press each point firmly into its socket until it clicks into place.

A step-by-step build guide will be published on [Instructables](https://www.instructables.com/).

## Project files

The editable Autodesk Fusion models, Python scripts, STL parts, and 3MF print projects are provided for making, adapting, and further developing the design.

## License

The Fusion models, STL files, 3MF projects, project images, and documentation
are available under [CC BY-NC 4.0](LICENSE.md). The Python scripts use the
[MIT License](Fusion-Skripte/LICENSE). The CAD models were created with
Autodesk Fusion for personal use.
