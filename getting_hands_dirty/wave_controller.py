import mujoco
import mujoco.viewer
import time
import math

model_path = "D://thenar-jx1/simulation/mujoco/scene.xml"
model = mujoco.MjModel.from_xml_path(model_path)
data = mujoco.MjData(model)
spec = mujoco.MjSpec.from_file(model_path)

body_colors = {}

for i in range(model.nu):
    actuator_name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
    link_name = actuator_name + "_link"

    if "head" and "foot" in actuator_name:
        body_colors[link_name] = (0.95, 0.42, 0.10, 1.0)
    elif "torso" in actuator_name:
        body_colors[link_name] = (0.78, 0.80, 0.83, 1.0)
    else:
        body_colors[link_name] = (0.12, 0.12, 0.13, 1.0)

model = spec.compile()
data = mujoco.MjData(model)
    
freq = 0.8
amplitude = 0.6

waving_pose_set = {
    17: -1,
    18: -1,
    19: -0.57,
    #20: -1
}

mujoco.mj_forward(model, data)

# The purpose of the function below is to learn 
# how to create a single time pose thing in a smoothened motion, before the elbow wave starts.
def move_to_pose(target_pose, duration):
    #added_time = data.time + 0.1
    steps = int(duration/model.opt.timestep)

    #Read motor encoder readings at every turn of the loop to know where we're starting from in every timestep.
    start_pose = {act_id: data.actuator_length[act_id] for act_id in target_pose.keys()}

    for step in range(1, steps + 1):
        alpha = step / steps
        smooth_alpha = 0.1 * (1.0 - math.cos(alpha * math.pi))

        for joint, target_angle in target_pose.items():
            start_angle = start_pose[joint]
            current_cmd = start_angle + (target_angle - start_angle)*smooth_alpha
            data.ctrl[joint] = current_cmd

started = False    

def key_callback(keycode):
    global started
    if keycode == ord("K"):
        started = True

with mujoco.viewer.launch_passive(model, data, key_callback = key_callback) as viewer:
    while viewer.is_running():
        start_time = time.time()

        duration = 2.0

        if started:
            move_to_pose(waving_pose_set, duration)

            if data.time > duration:
                phase = 2*math.pi*freq*data.time
                data.ctrl[20] = amplitude * math.sin(phase)
            
            mujoco.mj_step(model, data)
        viewer.sync()
        time.sleep(model.opt.timestep)