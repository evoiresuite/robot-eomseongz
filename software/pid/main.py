from pid import PID

if __name__ == "__main__":
    pid = PID(1.0, 0.1, 0.05)
    pos, dt = 0.0, 0.1
    for _ in range(50):
        pos += pid.update(10.0, pos, dt) * dt
    print(f"Final position: {pos:.3f}")
