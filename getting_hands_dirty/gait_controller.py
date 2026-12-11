import mujoco
import mujoco.viewer

model_path = 
model = mujoco.MjModel.from_xml_path(model_path)
data = mujoco.MjData()

with model.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
