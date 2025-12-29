class Robot:
    MAX_SPEED = 100  # Class variable - shared by all robots
    BATTERY_WARNING = 20

    def __init__(self, name):
        self.name = name

    def can_move_at(self, speed):
        return speed <= Robot.MAX_SPEED  # All robots use same limit


# Create robots
r1 = Robot("R2-D2")
r2 = Robot("Wall-E")

print(r1.can_move_at(120))  # False (exceeds MAX_SPEED)
print(r2.can_move_at(80))  # True

# Change limit for ALL robots instantly!
Robot.MAX_SPEED = 150

print(r1.can_move_at(120))  # Now True! (limit changed)
print(r2.can_move_at(80))  # Still True


