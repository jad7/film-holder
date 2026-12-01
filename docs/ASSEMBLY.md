# Assembly and setup

Start with the [parts and materials list](PARTS.md). The scanner has a film gate, a rear cover with cloth pads, optical adapters and two cassettes. Exact quantities, fastener sizes and steps for the cover and cassettes depend on which CAD revisions match the working build.

![SolidCraft exploded view of the gate and rear cover](figures/gate-cover-exploded.png)

*The V11 cover candidate sits above the gate, rail carriers and cloth-pad holders in this exploded view.*

## Screws and fasteners

The quantities below are for one scanner with the reorganized V11 gate and rear assembly. A count from CAD tells you how many positions the model has. Confirm the screw length and head against your printed parts where the table gives a trial size or leaves the length open.

![Assembled V11 gate and rear cover showing four small lift screws and two larger magnet adjusters](figures/gate-cover-assembled.png)

| Where | Quantity | Screw or fitting |
| --- | ---: | --- |
| Upper rail carriers to the front plate | 8 (4 per rail) | M2 countersunk, 90°. A flush M2×6 has about 1.6 mm of nominal engagement and 0.3 mm of room before it bottoms out. Check the actual screw in the printed rail and plate. |
| Rear cover mounting | 4 holes (2 per side) | M2. The cover has 1.7 mm blind pilots with 3.5 mm nominal depth. Check screw length against the printed mating part and the actual engagement. |
| Cloth-pad bases and inserts to the carriers | 4 (2 per pad) | M2×10 countersunk through the carrier and insert into the base. The V11 geometry leaves about 0.2 mm before the screw bottoms out. Check the fit with the full stack in place. |
| Rear pad lift | 4 in the current CAD | Printed M6×1 lift screws with integral washers. The earlier V11 notes say 2. Count the screws on your cover before printing the set. |
| Magnet adjustment | 2 | Printed M16×2 adjusters, about 10 mm long. |
| Gate-to-tube adapter | 4 positions | M3 for the 76×42 mm FrameCoupler v02. Check which side the heads go on and whether you can reach them with the rails fitted. An M3×8 through the 3.55 mm plate would reach about 0.45 mm past the 4 mm flange. Use a shorter screw if the tip needs to stay within the flange, and check thread engagement. |
| Short lens-side clamp, if used | 1 | M2. Check the length against the clamp and your lens. |
| Tripod adapter, if used | 2 at the scanner mount | M2 countersunk. The tripod side is 1/4″-20. |
| Filament straightener v02, if used | 6 | M2×5 with the heads on the outside face. The upper half is 3 mm thick and the blind pilots are 2.5 mm deep. An M2×6 can bottom out or damage the base. |

The [v02 cassette prototype notes](#4-fit-the-optional-film-cassettes-and-scanner-support) below give the screws for that revision. The later cassette candidates have a different drive and latch.

## 1. Find the film plane

Set up your camera with the lens and any macro extension you plan to use. Hold a spare 35 mm negative flat in front of the backlight. Move the negative toward or away from the lens until the area you want to capture fills the frame. Magnify live view and focus on the grain or other fine detail. Check the center and all four corners. If one side looks softer, check that the camera is square to the film.

Measure from an accessible face on the lens or coupler to the film plane. Account for how far each sliding joint overlaps when you size the couplers. Before printing an adapter, check the barrel diameter and screw positions on your hardware. I kept the sliding extension adapter from FruitieX's modular scanner. [Original scanner and extension adapter by FruitieX](https://www.printables.com/model/244900-modular-print-in-place-35mm-film-scanner)

My setup uses a manual lens and a 20 mm macro extension I adapted for my camera. If your lens needs a macro extension, look for one that fits your camera mount. Measure between its mating faces and check focus with it installed.

## 2. Prepare the base and rails

Test-fit the base, rail carriers and fasteners. Deburr the film entrance, check the edges around the gate and wipe away any dust from sanding.

1. Cut smooth PLA filament straight from the spool to make the guides. I straightened mine in the two-piece jig. With the filament held straight, put the jig in water at about 60 °C for 5 minutes. Take it out and let it cool on a flat surface before opening it.
2. Once the PLA is cool and dry, use a utility knife to shave a shallow bevel along the last 5 mm or so of each end. The bevel gives the film a smoother entry. Run a finger along the guide to check for burrs and raised edges.
3. Dry-fit the PLA in the grooves, then glue it in with small dabs of superglue (cyanoacrylate). Keep glue off the exposed face and the beveled ends. Let it cure fully before feeding film.
4. Run a spare strip through before fitting the cover. Check that the guides support the edges and that the image area clears the printed parts.

![SolidCraft view of the film strip running between the PLA filament guides](figures/film-gate.png)

*The beige film strip runs between the gold PLA guides. The base is gray and the rail carriers are blue.*

On the straightener, the half with blind pilot holes goes below the half with through holes. Lay the filament in the grooves, line up the two halves and tighten the screws evenly. Support the thin v02 jig along its full length while it cools. Try the water bath on an offcut first if your jig or filament is different.

<!-- Add the labeled parts photo, a cross-section showing the correct filament placement, print orientation and fastener table. -->

## 3. Fit the cloth pads and adjust the cover

Use clean, soft, low-lint cloth. Cut it large enough to wrap the face of each pad. Tuck the edges into the clamp so the face stays smooth and the cut edges, seams and folds stay out of the film path. If your pad holder uses adhesive, keep it away from any surface that touches film. Replace the cloth if it picks up grit or starts to shed.

Fit the rear cover from the light side as shown in the assembly view. Start with light pad pressure and make small, even adjustments. A spare strip should slide through with light, even resistance while the cloth stays put.

Have the magnets ready before assembling the pressure mechanism. In use I turn the adjustment screws repeatedly to lift and lower the pads as needed. Pull the film through by hand and wind it onto the take-up spool yourself. A tightly curled leader can catch on a pad. Lift the tip gently with a fingernail, a smooth plastic spatula or a small tape tab on a sacrificial part of the leader, keeping the tool and adhesive away from the image area.

<!-- Add scanner-interior.jpg here when available. -->

Look for scratches under angled light and check for lint. Take a test shot, ease the pressure and take another to see how the film sits. A soft corner can come from film curl, camera tilt or a change in focus. [Kodak's guide to handling processed film](https://www.kodak.com/en/motion/page/handling-of-processed-film/)

<!-- Add the rear-cover revision, fastening and pad-adjustment sequence, exact cloth used, cut template, and pad close-up. -->

## 4. Fit the optional film cassettes and scanner support

Cut short pieces of filament for the lid hinge pins. Check that each lid pivots freely and the pins stay put. Line up the feed and take-up slots with the guides so the strip clears both joints. Make sure the leader holds on the reel and wind a few test frames before loading a full roll.

My spools don't always grip the leader reliably. Watch the first few turns and reseat the leader if it slips. I'd redesign that part.

The v02 prototype uses 2 M2×8 screws at the plate, 1 M2×4 at the lower spindle retainer, 1 M2×4 as the drive stop and 1 M2×5 at the lid, per cassette. Use the fastener list for your revision if yours has the later screwless latch or a different spindle.

I supported the scanner on Matvey's fully printable folding tripod v3.1. Fit the printed adapter between the base and the tripod. The scanner can sit at a slight angle to the lens. Check focus in the center and all four corners, then adjust the support or camera until the film plane is square to the optical axis. [Tripod v3.1 by Matvey](https://www.printables.com/model/241223-tripod-universal-foldable-fully-printable-v31)

![SolidCraft exploded view of a film cassette](figures/cassette-exploded.png)

*Shell, lid, reel and drive parts from the plain-bearing cassette prototype.*

<!-- Add left/right cassette file names, spindle and lid assembly, winding direction and a leader-loading photo for the final selection. -->

## 5. Set the backlight and scan

![The working scanner in front of a red MacBook backlight](photos/02-scanner-overhead-red.jpg)

I used a MacBook screen behind the film. Start with an even white field at a fixed brightness. Turn off True Tone, Night Shift and automatic brightness. If the screen's pixel pattern shows up in the image, move it farther from the film or add diffusion. Take a blank frame and check for dark corners or a color cast that varies across the frame.

Once the optical assembly is in place, refocus on the film. Check sharpness, exposure and color on a few test frames before scanning the roll.

For separate red, green and blue exposures, try the experimental [Screenlight setup](../tools/screenlight/README.md). A screen has a different RGB spectrum and timing from a dedicated film-scanning light. [NegPy's camera scanning guide](https://github.com/marcinz606/NegPy/blob/main/docs/CAMERA_SCANNING.md)
