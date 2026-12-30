# Sources of the figures

Each figure of the selected publications follows one real example of its paper. This folder holds the images and numbers of these examples. `tools/make_figures.py` writes them into the SVG files.

| File | Paper | Where it comes from |
|---|---|---|
| `radiology_input.jpg`, `radiology_map.jpg` | RADIOlogy (WACV 2027) | The metal nut and its anomaly map in the method figure of the paper (`assets/method.png` in the code repository). The prompts in the figure are the state words of the code, `{} with defect` and `flawless {}`, with the class name `metal nut`. |
| `spectre_ct.jpg` | SPECTRE (CVPR 2026) | The CT slice in the overview figure of the paper. The report text in the figure, "acute ruptured appendicitis", is from the same overview figure. |
| `gsmoe_scores.json` | GS-MoE (ICCV 2025) | Figures 2 and 3 of the paper, the two score plots of one training video at the end of training (`abnormal_topk` and `plot`). The values were read from the rendered plots and are not the raw output of the model. The file says which values were hidden under another line and are interpolated. |
| `pivad_rgb.jpg`, `pivad_pose.jpg`, `pivad_depth.jpg`, `pivad_masks.jpg` | PI-VAD (CVPR 2025) | The shoplifting example in Figure 1 of the paper. The "Motion" tile of that figure is the same image as its "Depth" tile, so the figure on the site has no flow image and shows a few arrows as a sign for flow. |
| `calib_camera.jpg` | Camera calibration (WACV 2024) | The real camera image of Figure 7 (a), from a camera at Intersection 3. |
| `calib_bev.png` | Camera calibration (WACV 2024) | The bird's-eye view of Intersection 3, Figure 1 (c). |
| `calib_view1.png` to `calib_view6.png` | Camera calibration (WACV 2024) | The six dictionary images of Figure 2. It is not checked that they show Intersection 3. |

The three class colors of the calibration images were changed: road is grey, bicycle path is blue, terrain is light grey, and the area outside the map is white. In the paper they are red, green, blue and black.

The images show data of public datasets (for example UCF-Crime and MVTec AD), as published in the papers. Check the license of a dataset before you use one of these images elsewhere.
