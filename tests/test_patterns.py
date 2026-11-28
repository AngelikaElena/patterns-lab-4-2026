import pytest

from models import Circle, Point, Rectangle, Style, TextLabel
from visitors.concrete import TextRendererVisitor, DictExporterVisitor


# ТЕСТЫ ДЛЯ ПАТТЕРНА PROTOTYPE

def test_prototype_clone_creates_new_object() -> None:
    """Проверяет, что clone() возвращает новый объект того же типа."""
    original = Circle(Point(10, 10), 5, Style(fill="red"))
    cloned = original.clone()

    assert cloned is not original
    assert isinstance(cloned, Circle)
    assert cloned.center == original.center
    assert cloned.radius == original.radius
    assert cloned.style.fill == original.style.fill


def test_prototype_deep_copy() -> None:
    """
    Самое важное: проверяет, что клонирование глубокое.
    Если изменить стиль или позицию клона, оригинал не должен меняться.
    """
    original = Circle(Point(10, 10), 5, Style(fill="red"))
    cloned = original.clone()

    # Меняем данные у клона
    cloned.move(5, 5)
    cloned.style.fill = "blue"

    # Оригинал должен остаться нетронутым
    assert original.center == Point(10, 10)
    assert original.style.fill == "red"


# ТЕСТЫ ДЛЯ ПАТТЕРНА VISITOR

def test_text_renderer_visitor() -> None:
    """Проверяет, что Visitor правильно рендерит текст для всех фигур."""
    shapes = (
        Circle(Point(1, 2), 3, Style(fill="red")),
        Rectangle(Point(4, 5), 6, 7, Style(fill="blue")),
        TextLabel(Point(8, 9), "Hello", Style(font_family="Arial")),
    )

    visitor = TextRendererVisitor()
    for shape in shapes:
        shape.accept(visitor)

    assert len(visitor.lines) == 3
    assert "Circle(center=(1, 2), radius=3, fill=red)" in visitor.lines[0]
    assert "Rectangle(top_left=(4, 5), size=6x7, fill=blue)" in visitor.lines[1]
    assert "Text(position=(8, 9), text='Hello', font=Arial)" in visitor.lines[2]


def test_dict_exporter_visitor() -> None:
    """Проверяет, что Visitor правильно экспортирует фигуры в словарь."""
    shapes = (
        Circle(Point(1, 2), 3),
        Rectangle(Point(4, 5), 6, 7),
    )

    visitor = DictExporterVisitor()
    for shape in shapes:
        shape.accept(visitor)

    assert len(visitor.result) == 2
    
    # Проверяем формат словаря для окружности
    assert visitor.result[0] == {
        "type": "circle", "x": 1, "y": 2, "radius": 3
    }
    
    # Проверяем формат словаря для прямоугольника
    assert visitor.result[1] == {
        "type": "rectangle", "x": 4, "y": 5, "width": 6, "height": 7
    }