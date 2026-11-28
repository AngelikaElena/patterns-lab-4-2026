from visitors.base import ShapeVisitor
from models import Circle, Rectangle, TextLabel

class TextRendererVisitor(ShapeVisitor):
    def __init__(self) -> None:
        self.lines: list[str] = []

    def visit_circle(self, circle: Circle) -> None:
        self.lines.append(f"Circle(center=({circle.center.x}, {circle.center.y}), radius={circle.radius}, fill={circle.style.fill})")

    def visit_rectangle(self, rectangle: Rectangle) -> None:
        self.lines.append(f"Rectangle(top_left=({rectangle.top_left.x}, {rectangle.top_left.y}), size={rectangle.width}x{rectangle.height}, fill={rectangle.style.fill})")

    def visit_text(self, text_label: TextLabel) -> None:
        self.lines.append(f"Text(position=({text_label.position.x}, {text_label.position.y}), text={text_label.text!r}, font={text_label.style.font_family})")


class DictExporterVisitor(ShapeVisitor):
    def __init__(self) -> None:
        self.result: list[dict] = []

    def visit_circle(self, circle: Circle) -> None:
        self.result.append({"type": "circle", "x": circle.center.x, "y": circle.center.y, "radius": circle.radius})

    def visit_rectangle(self, rectangle: Rectangle) -> None:
        self.result.append({"type": "rectangle", "x": rectangle.top_left.x, "y": rectangle.top_left.y, "width": rectangle.width, "height": rectangle.height})

    def visit_text(self, text_label: TextLabel) -> None:
        self.result.append({"type": "text", "x": text_label.position.x, "y": text_label.position.y, "text": text_label.text})