## Purpose and inspiration: This documentation aims to make JX1 less obscure and more accessible to  aspiring developers who are looking for an easy to start with humanoid on MuJoCo. I was inspired by the crisp and clear documentating style of robots on Webots.

JX1 happens to be a great robot to be the perfect starting point for aspiring humanoid robot programmers and developers. But, while the MuJoCo API is an easy grasp, the easily understood robot-specific documentation is something I find lacking for open-source robots.

Here is a reference diagram of the actuators labelled with their names and ids:
<p align="center">
  <img src="JX1_actuator_labelled.jpg" alt="bg" width="1100" height="500"/>
</p>

List of IDs and their respective actuator labels:
  ID: **0**, Actuator name: **left_hip_yaw**
  ID: **1**, Actuator name: **left_hip_roll**
  ID: **2**, Actuator name: **left_hip_pitch**
  ID: **3**, Actuator name: **left_knee**
  ID: **4**, Actuator name: **left_ankle_pitch**
  ID: **5**, Actuator name: **left_ankle_roll**
  ID: **6**, Actuator name: **right_hip_yaw**
  ID: **7**, Actuator name: **right_hip_roll**
  ID: **8**, Actuator name: **right_hip_pitch**
  ID: **9**, Actuator name: **right_knee**
  ID: **10**, Actuator name: **right_ankle_pitch**
  ID: **11**, Actuator name: **right_ankle_roll**
  ID: **12**, Actuator name: **waist_yaw**
  ID: **13**, Actuator name: **left_shoulder_pitch**
  ID: **14**, Actuator name: **left_shoulder_roll**
  ID: **15**, Actuator name: **left_shoulder_yaw**
  ID: **16**, Actuator name: **left_elbow**
  ID: **17**, Actuator name: **right_shoulder_pitch**
  ID: **18**, Actuator name: **right_shoulder_roll**
  ID: **19**, Actuator name: **right_shoulder_yaw**
  ID: **20**, Actuator name: **right_elbow**
  ID: **21**, Actuator name: **neck_yaw**
  ID: **22**, Actuator name: **neck_pitch**
