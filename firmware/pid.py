class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, limit=100.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.limit = limit
        self.integral = 0.0
        self.prev_error = None

    def compute(self, setpoint, measured, dt):
        error = setpoint - measured
        derivative = 0.0
        if self.prev_error is not None:
            derivative = (error - self.prev_error) / dt
        self.prev_error = error
        integral = self.integral + error * dt
        output = self.kp * error + self.ki * integral + self.kd * derivative
        limited = max(-self.limit, min(self.limit, output))
        # anti-windup: integral ditahan saat output mentok
        if output == limited or error * output < 0:
            self.integral = integral
        return limited
