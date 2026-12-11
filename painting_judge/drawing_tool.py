from .canvas import Canvas
import math
def draw_rectangle(canvas, point1, point2, color):
    """
    Calculate the width and height of a rectangle and 
    put into the function to draw_rectangle
    """
    point1_normalized = single_point_normalization(point1)
    point2_normalized = single_point_normalization(point2)
    x1, y1 = point1_normalized
    x2, y2 = point2_normalized
    left = min(x1, x2)
    right = max(x1, x2)
    bottom = max(y1, y2)
    top = min(y1, y2)
    canvas.draw.rectangle([left, top, right, bottom], fill=color)
    
def draw_ellipse(canvas, point1, point2, color):
    point1_normalized = single_point_normalization(point1)
    point2_normalized = single_point_normalization(point2)
    x1, y1 = point1_normalized
    x2, y2 = point2_normalized
    left = min(x1, x2)
    right = max(x1, x2)
    bottom = max(y1, y2)
    top = min(y1, y2)
    canvas.draw.ellipse([left, top, right, bottom], fill=color)

def draw_line(canvas, point1, point2, color):
    point1_normalized = single_point_normalization(point1)
    point2_normalized = single_point_normalization(point2)
    x1, y1 = point1_normalized
    x2, y2 = point2_normalized
    canvas.draw.line([x1, y1, x2, y2], fill=color)

def draw_polygon(canvas, points, color):
    input_coordinates = []
    for item in point_normalization(points):
        x, y = item
        input_coordinates.append(x)
        input_coordinates.append(y)
    canvas.draw.polygon(input_coordinates, fill=color)

def single_point_normalization(point, canvas=None):
    if not isinstance(point, (list, tuple)) or len(point) != 2:
        raise ValueError(
            f"Invalid point structure: {point}. Expected [x, y]."
        )

    normalized = []

    for coordinate in point:
        if isinstance(coordinate, bool):
            raise ValueError(f"Invalid coordinate: {coordinate}")

        try:
            number = float(coordinate)
        except (ValueError, TypeError):
            raise ValueError(
                f"Invalid coordinate: {coordinate}. Expected a number."
            )

        if not math.isfinite(number) or not number.is_integer():
            raise ValueError(
                f"Invalid coordinate: {coordinate}. Expected an integer."
            )

        normalized.append(int(number))

    x, y = normalized

    if canvas is not None:
        if not (0 <= x <= canvas.width):
            raise ValueError(f"X coordinate out of bounds: {x}")

        if not (0 <= y <= canvas.height):
            raise ValueError(f"Y coordinate out of bounds: {y}")

    return tuple(normalized)


def point_normalization(point_list, canvas=None, min_points=3):
    if not isinstance(point_list, (list, tuple)):
        raise ValueError("Points must be a list of coordinates.")

    if len(point_list) < min_points:
        raise ValueError(
            f"At least {min_points} points are required."
        )

    return [
        single_point_normalization(point, canvas)
        for point in point_list
    ]

def normalize_positive_integer(value, name):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a positive integer.")

    try:
        number = float(value)
    except (ValueError, TypeError):
        raise ValueError(f"{name} must be a positive integer.")

    if not math.isfinite(number) or not number.is_integer():
        raise ValueError(f"{name} must be a positive integer.")

    number = int(number)

    if number <= 0:
        raise ValueError(f"{name} must be greater than 0.")

    return number


def normalize_angle(value, name):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a valid number.")

    try:
        number = float(value)
    except (ValueError, TypeError):
        raise ValueError(f"{name} must be a valid number.")

    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite.")

    return number

def draw_rounded_rectangle(canvas, point1, point2, color, radius=15):
    p1 = single_point_normalization(point1, canvas)
    p2 = single_point_normalization(point2, canvas)
    radius = normalize_positive_integer(radius, "Radius")
    x1, y1 = p1
    x2, y2 = p2

    canvas.draw.rounded_rectangle(
        [min(x1, x2), min(y1, y2),
         max(x1, x2), max(y1, y2)],
        radius=radius,
        fill=color
    )

def draw_arc(canvas, point1, point2, start_angle, end_angle,
             color, width=2):
    p1 = single_point_normalization(point1, canvas)
    p2 = single_point_normalization(point2, canvas)
    start_angle = normalize_angle(start_angle, "Start angle")
    end_angle = normalize_angle(end_angle, "End angle")
    width = normalize_positive_integer(width, "Width")
    x1, y1 = p1
    x2, y2 = p2

    canvas.draw.arc(
        [min(x1, x2), min(y1, y2),
         max(x1, x2), max(y1, y2)],
        start=start_angle,
        end=end_angle,
        fill=color,
        width=width
    )

def draw_chord(canvas, point1, point2, start_angle, end_angle,
               color):
    p1 = single_point_normalization(point1, canvas)
    p2 = single_point_normalization(point2, canvas)
    start_angle = normalize_angle(start_angle, "Start angle")
    end_angle = normalize_angle(end_angle, "End angle")
    x1, y1 = p1
    x2, y2 = p2

    canvas.draw.chord(
        [min(x1, x2), min(y1, y2),
         max(x1, x2), max(y1, y2)],
        start=start_angle,
        end=end_angle,
        fill=color
    )


def draw_pieslice(canvas, point1, point2, start_angle, end_angle,
                  color):
    p1 = single_point_normalization(point1, canvas)
    p2 = single_point_normalization(point2, canvas)
    start_angle = normalize_angle(start_angle, "Start angle")
    end_angle = normalize_angle(end_angle, "End angle")
    x1, y1 = p1
    x2, y2 = p2

    canvas.draw.pieslice(
        [min(x1, x2), min(y1, y2),
         max(x1, x2), max(y1, y2)],
        start=start_angle,
        end=end_angle,
        fill=color
    )


def draw_circle(canvas, center, radius, color):
    cx, cy = single_point_normalization(center, canvas)
    radius = normalize_positive_integer(radius, "Radius")
    canvas.draw.ellipse(
        [cx - radius, cy - radius,
         cx + radius, cy + radius],
        fill=color
    )


def draw_polyline(canvas, points, color, width=2):
    normalized_points = point_normalization(
        points, canvas, min_points=2
    )
    width = normalize_positive_integer(width, "Width")
    if len(normalized_points) < 2:
        raise ValueError("A polyline requires at least 2 points.")

    canvas.draw.line(
        normalized_points,
        fill=color,
        width=width,
        joint="curve"
    )
           
if __name__ == "__main__":
    canvas_test = Canvas()
    draw_rectangle(canvas_test,  (10, 10), (70, 60), "red")
    draw_ellipse(canvas_test, (90, 10), (160, 60), "yellow")
    draw_line(canvas_test, (10, 90), (80, 150), "black")
    points_list = [
    (110, 100),
    (170, 100),
    (160, 150),
    (140, 180),
    (120, 150)
    ]
    draw_polygon(canvas_test, points_list, "green")
    draw_rounded_rectangle(
        canvas_test,
        (10, 110),
        (60, 155),
        "saddlebrown",
        "8"
    )
    draw_arc(
        canvas_test,
        (65, 20),
        (140, 95),
        "180",
        "360",
        "blue",
        "3"
    )
    draw_chord(
        canvas_test,
        (115, 105),
        (155, 145),
        "0",
        "180",
        "purple"
    )
    draw_pieslice(
        canvas_test,
        (145, 105),
        (190, 150),
        "30",
        "150",
        "orange"
    )
    draw_circle(
        canvas_test,
        (35, 85),
        "10",
        "red"
    )
    draw_polyline(
        canvas_test,
        [(65, 180), (90, 165), (115, 180), (140, 165)],
        "black",
        "3")
    canvas_test.save("Tool test.png")