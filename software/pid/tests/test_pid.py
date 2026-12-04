import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pid import PID

def test_proportional_output():
    pid = PID(2.0, 0.0, 0.0)
    assert pid.update(10.0, 0.0, 0.1) == 20.0

def test_output_clamped():
    pid = PID(100.0, 0.0, 0.0, out_min=-10, out_max=10)
    assert pid.update(10.0, 0.0, 0.1) == 10

def test_anti_windup_limits_integral():
    pid = PID(1.0, 1.0, 0.0, out_min=-10, out_max=10)
    for _ in range(100):
        pid.update(100.0, 0.0, 0.1)
    assert pid.integral == 0.0
