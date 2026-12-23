from pid import PID

pid = PID(kp=2.0, ki=4.0, kd=0.01)
speed = 0.0
dt = 0.05

for step in range(1, 101):
    output = pid.compute(80.0, speed, dt)
    speed += (output - speed) * dt / 0.5
    if step % 10 == 0:
        print(f"t={step * dt:.1f}s  kecepatan={speed:.1f}")
