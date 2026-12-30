# Donor notes (starter)
Footage: stylized (MMD-style) dance. BlazePose stage pass exists; fingers and face unusable from it.
Donor: RTMW/DWPose whole-body ONNX via scripts/donor_rtmw.py. Model input 384x288, SimCC split ratio 2.0.
Person box: derive from stage landmarks, temporally smoothed, expand to model aspect.
