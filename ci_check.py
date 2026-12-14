
import numpy as np


def rotate_points(points, angle_degrees):
    angle = np.radians(angle_degrees)

    rotation = np.array([
        [np.cos(angle), -np.sin(angle)],
        [np.sin(angle),  np.cos(angle)]
    ])

    return points @ rotation.T


def main():
    point = np.array([[1.0, 0.0]])

    rotated = rotate_points(point, 90)

    assert np.allclose(
        rotated,
        [[0.0, 1.0]],
        atol=1e-7
    )

    petal_count = 12

    angles = np.arange(petal_count) * (360 / petal_count)

    assert len(angles) == 12

    print("NumPy checks passed!")
    print("Petal count:", petal_count)
    print("Petal angles:", angles)


if __name__ == "__main__":
    main()
