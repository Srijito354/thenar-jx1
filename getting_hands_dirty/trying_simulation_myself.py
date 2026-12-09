import time
import math
import mujoco
import mujoco.viewer

model_path = "D://thenar-jx1/simulation/mujoco/jx1.xml"
model = mujoco.MjModel.from_xml_path(model_path)
data = mujoco.MjData(model)

spec = mujoco.MjSpec.from_file(model_path)

# Example: recolor specific body visual geoms to match the reference look
#body_colors = {
#    "head_link": (0.95, 0.42, 0.10, 1.0),          # orange head
#    "left_foot_link": (0.95, 0.42, 0.10, 1.0),     # orange foot
#    "right_foot_link": (0.95, 0.42, 0.10, 1.0),    # orange foot
#    "neck_link": (0.12, 0.12, 0.13, 1.0),          # dark neck
#    "left_hip_roll_link": (0.12, 0.12, 0.13, 1.0), # dark actuator housing
#    "right_hip_roll_link": (0.12, 0.12, 0.13, 1.0),
#    "torso_link": (0.78, 0.80, 0.83, 1.0),         # light-grey chassis
#}

body_colors = {}

for i in range(model.nu):
    actuator_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
    print(f"Actuator {i}: {actuator_name}")

    link_name = actuator_name + "_link"

    if "head" and "foot" in actuator_name:
        body_colors[link_name] = (0.95, 0.42, 0.10, 1.0)
    elif "torso" in actuator_name:
        body_colors[link_name] = (0.78, 0.80, 0.83, 1.0)
    else:
        body_colors[link_name] = (0.12, 0.12, 0.13, 1.0)

for body in spec.worldbody.find_all("body"):
  if body.name in body_colors:
    for geom in body.geoms:
      if geom.classname.name.endswith("visual") or geom.group == 2:
        geom.rgba = body_colors[body.name]

model = spec.compile()
data = mujoco.MjData(model)

t = data.time
freq = 0.6
phase = 2*math.pi*freq*t
print(phase)

with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        start_time = time.time()
        #if (data.time % 1000 == 0):
            #print("Simulator timestep: ", data.time)
        t = data.time
        freq = 0.6
        phase = 2 * math.pi * freq * t

        # Test a gentle movement on one or two joints (stay well inside joint/ctrl ranges)
        knee_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, "left_knee")
        if knee_id != -1:
            data.ctrl[knee_id] = 0.35 + 0.25 * math.sin(phase)