from manim import *
import numpy as np

class VisualRepeatingDecimal(ThreeDScene):
    def construct(self):
        self.visual_example_1()
        self.visual_example_2()
        self.visual_comparison()
    
    def visual_example_1(self):
        title = MathTex("0.\\dot{3} = \\frac{1}{3}", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 원
        circle = Circle(radius=2.5, color=WHITE, stroke_width=3)
        circle.move_to(ORIGIN)
        
        # 3등분 선 (12시, 4시, 8시)
        lines = VGroup()
        for i in range(3):
            angle = -PI/2 + i * 2*PI/3
            end = 2.5 * np.array([np.cos(angle), np.sin(angle), 0])
            line = Line(ORIGIN, end, color=WHITE, stroke_width=2)
            lines.add(line)
        
        # 1/3 조각 채우기
        sector = Sector(
            radius=2.5,
            angle=2*PI/3,
            start_angle=-PI/2,
            color=YELLOW,
            fill_opacity=0.6,
            stroke_width=0
        )
        
        # 숫자
        nums = VGroup()
        for i in range(3):
            angle = -PI/2 + i * 2*PI/3 + PI/3
            num = MathTex(str(i+1), font_size=40, color=WHITE)
            num.move_to(1.8 * np.array([np.cos(angle), np.sin(angle), 0]))
            nums.add(num)
        
        self.play(Create(circle), Create(lines))
        self.play(FadeIn(sector))
        self.play(Write(nums))
        self.wait(0.5)
        
        fraction = MathTex("\\frac{1}{3}", font_size=40, color=YELLOW)
        fraction.next_to(circle, DOWN)
        self.play(Write(fraction))
        self.wait(2)
        self.clear()
    
    def visual_example_2(self):
        title = MathTex("0.1\\dot{6} = \\frac{1}{6}", font_size=40, color=GREEN)
        title.to_edge(UP)
        self.play(Write(title))
        
        circle = Circle(radius=2.5, color=WHITE, stroke_width=3)
        circle.move_to(ORIGIN)
        
        # 6등분 선
        lines = VGroup()
        for i in range(6):
            angle = -PI/2 + i * 2*PI/6
            end = 2.5 * np.array([np.cos(angle), np.sin(angle), 0])
            line = Line(ORIGIN, end, color=WHITE, stroke_width=2)
            lines.add(line)
        
        # 1/6 조각 채우기
        sector = Sector(
            radius=2.5,
            angle=2*PI/6,
            start_angle=-PI/2,
            color=GREEN,
            fill_opacity=0.6,
            stroke_width=0
        )
        
        nums = VGroup()
        for i in range(6):
            angle = -PI/2 + i * 2*PI/6 + PI/6
            num = MathTex(str(i+1), font_size=30, color=WHITE)
            num.move_to(1.8 * np.array([np.cos(angle), np.sin(angle), 0]))
            nums.add(num)
        
        self.play(Create(circle), Create(lines))
        self.play(FadeIn(sector))
        self.play(Write(nums))
        self.wait(0.5)
        
        fraction = MathTex("\\frac{1}{6}", font_size=40, color=GREEN)
        fraction.next_to(circle, DOWN)
        self.play(Write(fraction))
        self.wait(2)
        self.clear()
    
    def visual_comparison(self):
        title = Text("다양한 순환소수 비교", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        data = [
            ("0.\\dot{3}", "\\frac{1}{3}", BLUE),
            ("0.\\dot{6}", "\\frac{2}{3}", GREEN),
            ("0.\\dot{9}", "1", RED),
            ("0.\\dot{1}\\dot{2}", "\\frac{4}{33}", YELLOW)
        ]
        
        grid = VGroup()
        for i, (dec, frac, color) in enumerate(data):
            row, col = i//2, i%2
            g = VGroup(
                MathTex(dec, color=color, font_size=40),
                MathTex("=", font_size=40),
                MathTex(frac, color=color, font_size=40)
            )
            g.arrange(RIGHT, buff=0.2)
            g.move_to(2.5 * np.array([col-0.5, -row+0.5, 0]))
            grid.add(g)
        
        self.play(Write(grid))
        for g in grid:
            self.play(Create(SurroundingRectangle(g, color=g[0].color, buff=0.3)))
        
        self.wait(2)