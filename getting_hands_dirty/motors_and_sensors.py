import mujoco
import mujoco.viewer
import time
import os
import math

model = mujoco.MjModel.from_xml_path("D:/thenar-jx1/simulation/mujoco/scene.xml")
data = mujoco.MjData(model)

amplitude = 0.5
freq = 0.5

with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        step_start = time.time()

        data.ctrl[22] = amplitude * math.sin(2*math.pi*freq*data.time)

        mujoco.mj_step(model, data)
        viewer.sync()

        time_until_next_step = model.opt.timestep - (time.time() - step_start)
        
        print("Sensor readings: ", data.sensordata)

        if time_until_next_step > 0:
            time.sleep(time_until_next_step)

# Loading sensors and control motors.
#for i in range(model.nu):
#    actuator_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
#    print(f"Actuator {i}: {actuator_name}")

#data.ctrl[22] = 0.5
#print("Sensor readings: ", data.sensordata)