from dataclasses import dataclass, field

from .geometry import Point
from .style import Style
from typing import Any
import copy

@dataclass
class Circle:
    center: Point
    radius: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.center = Point(self.center.x + dx, self.center.y + dy)

    def accept(self, visitor: Any) -> None:
        visitor.visit_circle(self)

    def clone(self) -> "Circle": 
        return copy.deepcopy(self)


@dataclass
class Rectangle:
    top_left: Point
    width: float
    height: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.top_left = Point(self.top_left.x + dx, self.top_left.y + dy)

    def accept(self, visitor: Any) -> None:
        visitor.visit_rectangle(self)

    def clone(self) -> "Rectangle": 
        return copy.deepcopy(self)

@dataclass
class TextLabel:
    position: Point
    text: str
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.position = Point(self.position.x + dx, self.position.y + dy)

    def accept(self, visitor: Any) -> None:
            visitor.visit_text(self)

    def clone(self) -> "TextLabel": 
            return copy.deepcopy(self)
