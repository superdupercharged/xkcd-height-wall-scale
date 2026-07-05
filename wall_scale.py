import math

# Settings for your 5m wall
h_min = 1.7          # bottom: human height / ground level (m)
h_mars = 1.33e11     # Mars distance (comic value) in meters
wall_height = 5.0    # your wall in meters

log_range = math.log10(h_mars / h_min)
print(f"Log10 range: {log_range:.3f}\n")

def position(h):
    if h <= h_min:
        return 0.0
    return wall_height * math.log10(h / h_min) / log_range

# Add/remove objects here as needed
objects = [
    ("Ground / Humans", 1.7),
    ("Great Pyramid", 140),
    ("Eiffel Tower", 325),
    ("Burj Khalifa", 828),
    ("Mount Everest", 8848),
    ("Airliners", 12000),
    ("Kármán line", 100000),
    ("ISS", 422500),
    ("Moon", 3.844e8),
    ("Venus (comic)", 1.14e11),
    ("Mars", 1.33e11),
    ("Sun", 1.49e11),
    ("Jupiter (comic)", 9.28e11),
    ("Saturn (comic)", 1.67e12),
    # Add more planets or whatever
]

print("Object                          | h (m)        | Position (m from bottom)")
print("-" * 70)
for name, h in objects:
    s = position(h)
    print(f"{name:30} | {h:12.2e} | {s:6.2f}")
