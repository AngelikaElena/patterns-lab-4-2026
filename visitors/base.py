from abc import ABC, abstractmethod

class ShapeVisitor(ABC):
    @abstractmethod
    def visit_circle(self, circle) -> None: pass
    @abstractmethod
    def visit_rectangle(self, rectangle) -> None: pass
    @abstractmethod
    def visit_text(self, text_label) -> None: pass