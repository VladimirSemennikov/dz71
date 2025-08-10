import pytest

from main import Circle, Rectangle, Shape

class TestShare:
    @pytest.fixture
    def circle(self):
        Circle(Shape)
    @pytest.fixture
    def rectangle(self):
        Rectangle(Shape, Shape)

    def test_circle_area(self, circle):
        circle = Circle(2)
        assert circle.area() == 12.566370614359172
        circle = Circle(4)
        assert circle.area() == 50.26548245743669

    def test_rectangle_area(self, rectangle):
        rectangle = Rectangle(5,5)
        assert rectangle.area() == 25

        rectangle = Rectangle(6,6)
        assert rectangle.area() == 36

        rectangle = Rectangle(8,8)
        assert rectangle.area() == 64