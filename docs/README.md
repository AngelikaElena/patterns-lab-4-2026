# Диаграмма и анализ

После выполнения задания поместите сюда структурную диаграмму итогового решения.

В корневом README дополнительно зафиксируйте:

1. две исходные проектные проблемы;
2. два выбранных шаблона;
3. рассмотренные альтернативы;
4. аргументацию выбора.

# Структурная диаграмма решения

Ниже представлена UML-диаграмма классов, демонстрирующая совместное применение паттернов **Visitor** и **Prototype**.

```mermaid
classDiagram
    direction TB

    %% Prototype
    class Circle {
        +Point center
        +float radius
        +Style style
        +move(dx, dy)
        +clone() Circle
        +accept(visitor)
    }
    class Rectangle {
        +Point top_left
        +float width
        +float height
        +Style style
        +move(dx, dy)
        +clone() Rectangle
        +accept(visitor)
    }
    class TextLabel {
        +Point position
        +string text
        +Style style
        +move(dx, dy)
        +clone() TextLabel
        +accept(visitor)
    }

    %% Visitor
    class ShapeVisitor {
        <<interface>>
        +visit_circle(circle)
        +visit_rectangle(rectangle)
        +visit_text(text_label)
    }
    class TextRendererVisitor {
        +list lines
        +visit_circle(circle)
        +visit_rectangle(rectangle)
        +visit_text(text_label)
    }
    class DictExporterVisitor {
        +list result
        +visit_circle(circle)
        +visit_rectangle(rectangle)
        +visit_text(text_label)
    }

    %% Relationships
    Circle ..|> ShapeVisitor : accept()
    Rectangle ..|> ShapeVisitor : accept()
    TextLabel ..|> ShapeVisitor : accept()

    ShapeVisitor <|.. TextRendererVisitor : implements
    ShapeVisitor <|.. DictExporterVisitor : implements

    class DrawingDocument {
        -list _shapes
        +add(shape)
        +move_all(dx, dy)
    }
    DrawingDocument o-- Circle
    DrawingDocument o-- Rectangle
    DrawingDocument o-- TextLabel