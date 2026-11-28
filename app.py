from document import DrawingDocument
from models import Circle, Point, Rectangle, Style, TextLabel
from visitors.concrete import TextRendererVisitor, DictExporterVisitor

def build_demo_document() -> DrawingDocument:
    document = DrawingDocument()

    # Создаем базовую фигуру
    original_circle = Circle(Point(10, 10), 5, Style(stroke="navy", fill="lightblue", stroke_width=2))
    document.add(original_circle)

    # ПАТТЕРН PROTOTYPE: Клонируем фигуру!
    cloned_circle = original_circle.clone()
    cloned_circle.move(15, 15) # Двигаем клон, чтобы он не накладывался
    document.add(cloned_circle)

    document.add(Rectangle(Point(20, 15), 30, 10, Style(stroke="navy", fill="lightblue", stroke_width=2)))
    document.add(TextLabel(Point(5, 40), "Design Patterns", Style(font_family="serif")))

    return document

def main() -> None:
    document = build_demo_document()

    # ПАТТЕРН VISITOR: Рендерим
    renderer = TextRendererVisitor()
    for shape in document.shapes():
        shape.accept(renderer)
    print("TEXT RENDER")
    print("\n".join(renderer.lines))
    print()

    # ПАТТЕРН VISITOR: Экспортируем
    exporter = DictExporterVisitor()
    for shape in document.shapes():
        shape.accept(exporter)
    print("DICT EXPORT")
    print(exporter.result)

if __name__ == "__main__":
    main()



# from document import DrawingDocument
# from legacy import export_to_dict, render_text
# from models import Circle, Point, Rectangle, Style, TextLabel


# def build_demo_document() -> DrawingDocument:
#     document = DrawingDocument()

#     style_1 = Style(stroke="navy", fill="lightblue", stroke_width=2)
#     style_2 = Style(stroke="navy", fill="lightblue", stroke_width=2)

#     document.add(Circle(Point(10, 10), 5, style_1))
#     document.add(Rectangle(Point(20, 15), 30, 10, style_2))
#     document.add(TextLabel(Point(5, 40), "Design Patterns", Style(font_family="serif")))

#     return document


# def main() -> None:
#     document = build_demo_document()

#     print("TEXT RENDER")
#     print(render_text(document.shapes()))
#     print()
#     print("DICT EXPORT")
#     print(export_to_dict(document.shapes()))


# if __name__ == "__main__":
#     main()
