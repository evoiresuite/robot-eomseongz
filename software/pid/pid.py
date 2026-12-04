class PID:
    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0  # accumulated error
        self.prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        derivative = (error - self.prev_error) / dt if dt > 0 else 0.0
        self.prev_error = error

        new_integral = self.integral + error * dt
        output = self.kp * error + self.ki * new_integral + self.kd * derivative

        # Anti-windup (clamping): integral hanya diperbarui jika output tidak jenuh
        if self.out_min < output < self.out_max:
            self.integral = new_integral
        return max(self.out_min, min(self.out_max, output))
