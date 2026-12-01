# What to print and what to supply

Use the STL list for your revision to check how many copies to print and which parts are left- or right-handed. The SolidCraft views show how the pieces fit together. See the [screw table](ASSEMBLY.md#screws-and-fasteners) for sizes and quantities.

## Printed parts by subassembly

| Subassembly | Parts to print |
| --- | --- |
| Film gate | Base plate, upper rail carriers and lower cloth retainers. The rail carriers hold cut lengths of PLA filament. |
| Rear cover and pressure pads | Rear housing, pad carrier, cloth-pad bases and inserts. Check your cover revision for adjustment and lift parts. |
| Film cassettes | Left and right shells and lids, reel hubs and flanges, shafts, retainers, handwheels and any latches or inserts listed for your pair. |
| Scanner optics | Gate-to-tube coupler and lens-side adapter sized for your setup. Get the matching sliding extension from its source project. |
| Optional accessories | Both halves of the filament straightener and the adapter that mounts the scanner base to the tripod. |

## Supply separately

| Item | Where it goes |
| --- | --- |
| Developed 35 mm film and a spare strip | Use the spare strip to check fit, dust and scratches at the gate before loading a roll. |
| Smooth PLA filament straight from the spool | Cut it to length and seat it in the rail grooves. The CAD shows four guide lengths of nominally 1.75 mm filament along the two edges of the film. |
| Superglue (cyanoacrylate) | A few dabs hold the PLA guides in their printed grooves. |
| Short pieces of filament | Cut the cassette hinge pins to length and check that the lids move freely. The latch shown in the CAD also uses a filament pin. |
| Clean, low-lint cloth | Wrap the pad faces and tuck the folds into the retainers, out of the film path. |
| Screws and hardware | Match the screw heads and lengths to your parts. The magnetic cover uses magnets. The ball-bearing cassette uses a steel thrust ball. |
| Camera, lens and backlight | Check focus with your own camera and lens. I used a manual lens, a 20 mm macro extension I adapted for my camera, and a MacBook screen for the backlight. |
| Folding tripod v3.1 | I used it to support the scanner. Get the tripod's print files from Matvey's project. [Tripod v3.1 by Matvey](https://www.printables.com/model/241223-tripod-universal-foldable-fully-printable-v31) |

In the CAD, `Reference_Film`, `Reference_Cloth`, `Filament_*_Reference`, `Ref_FilamentPin_*` and the magnet references stand for the materials you fit during assembly. Skip the cassette's `Ref_Plate` when printing. It shows where the cassette mounts. The printable base plate is in the gate files.

## V11 gate and rear cover STL list

The following quantities match the [V11 SolidCraft assembly](../cad/assemblies/gate-cover-public.sc). The candidate files use millimeters and retain their CAD orientation. Orient them in your slicer.

| STL | SolidCraft body | Quantity |
| --- | --- | ---: |
| `gate-plate.stl` | `Gate_Plate` | 1 |
| `upper-rail.stl` | `Rail_Positive_Upper` | 2 |
| `lower-cloth-retainer-left.stl` | `Cloth_Retainer_Left` | 1 |
| `lower-cloth-retainer-right.stl` | `Cloth_Retainer_Right` | 1 |
| `rear-cover.stl` | `Magnetic_Upper_Base` | 1 |
| `pressure-carrier.stl` | `Magnetic_Pad_Carrier_Right` | 2 |
| `magnet-adjustment-screw-m16.stl` | `Magnet_Adjustment_Screw_Right` | 2 |
| `lift-screw-m6.stl` | `V10_Lift_Screw_Master` | 4 in CAD |
| `cloth-pad-base-left.stl` | `WrapPad_Left_Base` | 1 |
| `cloth-pad-base-right.stl` | `WrapPad_Right_Base` | 1 |
| `cloth-pad-insert-left.stl` | `WrapPad_Left_Insert` | 1 |
| `cloth-pad-insert-right.stl` | `WrapPad_Right_Insert` | 1 |

[Assembly and setup](ASSEMBLY.md)
