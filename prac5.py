import matplotlib.pyplot as plt

def circle(xc, yc, r):
    x, y = 0, r
    p = 1 - r
    pts = []

    while x <= y:
        # Add 8 symmetric points
        for a, b in [(x, y), (y, x)]:
            pts.append((xc + a, yc + b))
            pts.append((xc - a, yc + b))
            pts.append((xc + a, yc - b))
            pts.append((xc - a, yc - b))

        x += 1
        if p < 0:
            p = p + 2 * x + 1
        else:
            y -= 1
            p = p + 2 * (x - y) + 1

    return pts

pts = circle(0, 0, 10)
xs, ys = zip(*pts)

plt.scatter(xs, ys, color="blue", s=20)
plt.axis("equal")
plt.grid(True)
plt.show()
