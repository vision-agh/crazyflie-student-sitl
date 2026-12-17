"""Connects your planner and controller to the Crazyflie. The same file flies in SITL and arena."""

from cf_lab.api import Stack

from student_stack.controller import GeometricController
from student_stack.planner import CirclePlanner


class MyStack(Stack):
    rate_hz = 100.0

    def __init__(self, vehicle):
        super().__init__(vehicle)
        self.planner = CirclePlanner()
        self.controller = GeometricController(vehicle)
        self.duration = self.planner.duration

    def reference(self, t):
        return self.planner.reference(t)

    def control(self, t, state):
        # Return Wrench(thrust [N], torque [N m]) or MotorThrusts([M1, M2, M3, M4] in N)
        return self.controller.control(state, self.reference(t))
