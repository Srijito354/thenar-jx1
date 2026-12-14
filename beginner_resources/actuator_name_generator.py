import mujoco

model = mujoco.MjModel.from_xml_path("/thenar-jx1/simulation/mujoco/jx1.xml")
data = mujoco.MjData(model)

for i in range(model.nu):
    actuator_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
    print(f"ID: {i}, Actuator name: {actuator_name}")