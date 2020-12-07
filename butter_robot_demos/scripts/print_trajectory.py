import numpy as np
from plot_functions import plot_trajectory

path_to_file = '/home/tgrip/TheConstruct/ros_playgound/butter_robot_ws/src/butterrobot/butter_robot_demos/scripts/'
open_loop_trajectory = np.load(path_to_file+'trajectory.npy')
plot_trajectory(open_loop_trajectory)