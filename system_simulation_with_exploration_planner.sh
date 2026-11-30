#!/bin/bash
# export __NV_PRIME_RENDER_OFFLOAD=0
# export __GLX_VENDOR_LIBRARY_NAME=mesa


SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

cd $SCRIPT_DIR
source ./install/setup.bash
# Use VirtualGL for Unity when it is installed (remote desktop on a GPU node); without it Unity renders on the CPU.
# Not for the whole script: VirtualGL's library-loading hook breaks PyTorch's cuDNN in the Python nodes,
# and RViz was slower with it than without.
$(command -v vglrun) ./src/base_autonomy/vehicle_simulator/mesh/unity/environment/Model.x86_64 &
sleep 3 
ros2 launch vehicle_simulator system_simulation_with_exploration_planner.launch &
sleep 1
ros2 run rviz2 rviz2 -d src/exploration_planner/tare_planner/rviz/tare_planner_ground.rviz