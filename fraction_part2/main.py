from manim import *
import numpy as np

class RepeatingDecimalToFraction(ThreeDScene):
    def construct(self):
        self.title_screen()
        self.method_explanation()
        self.formula_explanation()
        self.rational_relationship()
        self.conclusion()

    def title_screen(self):
        title = Text("순환소수의 분수 표현", font_size=60, color=BLUE)
        subtitle = Text("중학교 2학년 수학", font_size=40, color=YELLOW)
        subtitle.next_to(title, DOWN)
        
        circles = VGroup()
        for i in range(8):
            circle = Circle(radius=2 + i*0.3, color=BLUE_E, stroke_opacity=0.3)
            circle.rotate(i * PI/4)
            circles.add(circle)
        
        self.play(FadeIn(circles), run_time=2)
        self.play(Write(title), Write(subtitle), run_time=2)
        self.wait(2)
        self.play(FadeOut(circles), FadeOut(title), FadeOut(subtitle))

    def method_explanation(self):
        method_title = Text("1. 순환소수를 분수로 나타내는 방법", font_size=45, color=BLUE)
        method_title.to_edge(UP)
        self.play(Write(method_title))
        
        # 예제 1
        example1_label = Text("예제 1: ", font_size=40, color=WHITE)
        example1_math = MathTex(r"0.\dot{3}", "= ?", font_size=40, color=YELLOW)
        example1_group = VGroup(example1_label, example1_math)
        example1_group.arrange(RIGHT, buff=0.1)
        example1_group.move_to(UP * 2)
        self.play(Write(example1_group))
        
        step1 = MathTex(r"x = 0.\dot{3}", font_size=40)
        step2 = MathTex(r"10x = 3.\dot{3}", font_size=40)
        step3 = MathTex(r"10x - x = 3.\dot{3} - 0.\dot{3}", font_size=40)
        step4 = MathTex(r"9x = 3", font_size=40)
        step5 = MathTex(r"x = \frac{3}{9} = \frac{1}{3}", font_size=40)
        
        steps = VGroup(step1, step2, step3, step4, step5)
        steps.arrange(DOWN, buff=0.5)
        steps.next_to(example1_group, DOWN, buff=0.5)
        
        for step in steps:
            self.play(Write(step))
            self.wait(0.5)
        self.wait(1)
        
        # 화면 정리
        self.play(FadeOut(method_title), FadeOut(example1_group), FadeOut(steps))
        
        # 예제 2
        method_title2 = Text("1. 순환소수를 분수로 나타내는 방법", font_size=45, color=BLUE)
        method_title2.to_edge(UP)
        self.play(Write(method_title2))
        
        example2_label = Text("예제 2: ", font_size=40, color=WHITE)
        example2_math = MathTex(r"0.1\dot{6}", "= ?", font_size=40, color=GREEN)
        example2_group = VGroup(example2_label, example2_math)
        example2_group.arrange(RIGHT, buff=0.1)
        example2_group.move_to(UP * 2)
        self.play(Write(example2_group))
        
        ex2_step1 = MathTex(r"x = 0.1\dot{6}", font_size=40)
        ex2_step2 = MathTex(r"10x = 1.\dot{6}", font_size=40)
        ex2_step3 = MathTex(r"100x = 16.\dot{6}", font_size=40)
        ex2_step4 = MathTex(r"100x - 10x = 16.\dot{6} - 1.\dot{6}", font_size=40)
        ex2_step5 = MathTex(r"90x = 15", font_size=40)
        ex2_step6 = MathTex(r"x = \frac{15}{90} = \frac{1}{6}", font_size=40)
        
        ex2_steps = VGroup(ex2_step1, ex2_step2, ex2_step3, ex2_step4, ex2_step5, ex2_step6)
        ex2_steps.arrange(DOWN, buff=0.4)
        ex2_steps.next_to(example2_group, DOWN, buff=0.5)
        
        for step in ex2_steps:
            self.play(Write(step))
            self.wait(0.5)
        
        self.wait(2)
        self.play(FadeOut(method_title2), FadeOut(example2_group), FadeOut(ex2_steps))

    def formula_explanation(self):
        formula_title = Text("2. 순환소수를 분수로 나타내는 공식", font_size=45, color=BLUE)
        formula_title.to_edge(UP)
        self.play(Write(formula_title))
        
        # 일반 공식
        formula_text = MathTex(r"0.\dot{a}\dot{b}", "= ?", font_size=50, color=WHITE)
        formula_text.move_to(UP * 2.2)
        self.play(Write(formula_text))
        
        formula = MathTex(r"0.\dot{a}\dot{b} = \frac{ab}{99}", font_size=50)
        formula.next_to(formula_text, DOWN, buff=0.3)
        self.play(Write(formula))
        
        explanation = Text("순환마디의 숫자가 n개이면 분모는 9가 n개인 수", font_size=30)
        explanation.next_to(formula, DOWN, buff=0.7)
        self.play(Write(explanation))
        
        box = SurroundingRectangle(formula, color=YELLOW, buff=0.3)
        self.play(Create(box))
        self.wait(1)
        
        # 예제들
        examples_title = Text("예제:", font_size=35, color=BLUE)
        examples_title.next_to(explanation, DOWN, buff=0.5)
        self.play(Write(examples_title))
        
        # 세로 → 가로로 변경
        ex1 = MathTex(r"0.\dot{3} = \frac{3}{9} = \frac{1}{3}", font_size=30)
        ex2 = MathTex(r"0.\dot{1}\dot{2} = \frac{12}{99} = \frac{4}{33}", font_size=30)
        ex3 = MathTex(r"0.\dot{1}\dot{2}\dot{3} = \frac{123}{999} = \frac{41}{333}", font_size=30)

        examples = VGroup(ex1, ex2, ex3)
        examples.arrange(RIGHT, buff=0.6)  # ← DOWN 대신 RIGHT
        examples.next_to(examples_title, DOWN, buff=0.3)
        
        for ex in examples:
            self.play(Write(ex))
            self.wait(0.5)
        
        # 특별한 경우
        self.wait(1)
        special = MathTex(r"0.\dot{9} = \frac{9}{9} = 1", font_size=40, color=RED)
        special.next_to(examples, DOWN, buff=0.5)
        self.play(Write(special))
        
        self.play(special.animate.scale(1.2), run_time=0.5)
        self.play(special.animate.scale(1/1.2), run_time=0.5)
        
        self.wait(2)
        self.play(FadeOut(formula_title), FadeOut(formula_text), FadeOut(formula), 
                  FadeOut(explanation), FadeOut(box), FadeOut(examples_title),
                  FadeOut(examples), FadeOut(special))

    def rational_relationship(self):
    # 제목
        relation_title = Text("3. 유리수와 소수의 관계", font_size=45, color=BLUE)
        relation_title.to_edge(UP)
        self.play(Write(relation_title))
        
        # 유리수 정의
        rational_def = Text("유리수: 분수로 나타낼 수 있는 수", font_size=35, color=YELLOW)
        rational_def.next_to(relation_title, DOWN, buff=5)
        self.play(Write(rational_def))
        
        # ===== 벤 다이어그램 =====
        # 왼쪽: 유리수 집합 (파랑)
        circle1 = Circle(radius=2.8, color=BLUE, fill_opacity=0.1)
        circle1.shift(LEFT * 2.2)
        
        # 오른쪽: 소수 집합 (초록) - 겹치도록 배치
        circle2 = Circle(radius=2.8, color=GREEN, fill_opacity=0.1)
        circle2.shift(RIGHT * 2.2)
        
        # 집합 이름
        label1 = Text("유리수", font_size=35, color=BLUE)
        label1.move_to(circle1.get_center() + UP * 2.5)
        
        label2 = Text("소수", font_size=35, color=GREEN)
        label2.move_to(circle2.get_center() + UP * 2.5)
        
        # ===== 유리수 예시 (왼쪽 원 안, 왼쪽에 배치) =====
        rational_examples = VGroup(
            Text("0.25", font_size=26, color=BLUE),
            Text("0.5", font_size=26, color=BLUE),
            Text("0.265", font_size=26, color=BLUE),
            
        )
        rational_examples.arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        rational_examples.move_to(circle1.get_center() + LEFT * 1.1)
        
        # ===== 순환소수 (교집합 영역 - 가운데) =====
        repeating_title = Text("순환소수", font_size=28, color=YELLOW)
        repeating_title.move_to(ORIGIN + UP * 1.5)
        
        repeating_examples = VGroup(
            MathTex(r"0.\dot{3}", font_size=26, color=YELLOW),
            MathTex(r"0.\dot{1}\dot{2}", font_size=26, color=YELLOW),
            MathTex(r"0.\dot{1}\dot{2}\dot{3}", font_size=26, color=YELLOW)
        )
        repeating_examples.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        repeating_examples.next_to(repeating_title, DOWN, buff=0.3)
        
        # 교집합 강조 박스
        intersection_box = Rectangle(
            width=4.0, height=2.5, 
            color=YELLOW, fill_opacity=0.15, stroke_width=2
        )
        intersection_box.move_to(ORIGIN + UP * 0.3)
        
        # ===== 비순환소수 (오른쪽 원 안, 오른쪽에 배치) =====
        non_repeating_title = Text("비순환소수", font_size=28, color=RED)
        non_repeating_title.move_to(circle2.get_center() + RIGHT * 1.0 + UP * 0.5)
        
        non_repeating_examples = VGroup(
            MathTex(r"\pi = 3.14159...", font_size=24, color=RED),
            MathTex(r"\sqrt{2} = 1.41421...", font_size=24, color=RED)
        )
        non_repeating_examples.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        non_repeating_examples.next_to(non_repeating_title, DOWN, buff=0.2)
        
        # ===== 결론 (하단) =====
        conclusion = Text("모든 순환소수는 유리수이다!", font_size=35, color=YELLOW)
        conclusion.next_to(circle2, DOWN, buff=2.0)
        
        # ===== 애니메이션 =====
        # 1. 원과 라벨
        self.play(Create(circle1), Create(circle2))
        self.play(Write(label1), Write(label2))
        self.wait(0.5)
        
        # 2. 유리수 예시 (왼쪽)
        for ex in rational_examples:
            self.play(FadeIn(ex), run_time=0.3)
        self.wait(0.5)
        
        # 3. 교집합 강조 + 순환소수 (가운데)
        self.play(Create(intersection_box))
        self.play(Write(repeating_title))
        for ex in repeating_examples:
            self.play(FadeIn(ex), run_time=0.3)
        self.wait(0.5)
        
        # 4. 비순환소수 (오른쪽)
        self.play(Write(non_repeating_title))
        for ex in non_repeating_examples:
            self.play(FadeIn(ex), run_time=0.3)
        self.wait(0.5)
        
        # 5. 결론
        self.play(Write(conclusion))
        self.play(conclusion.animate.scale(1.1), run_time=0.5)
        self.play(conclusion.animate.scale(1/1.1), run_time=0.5)
        
        self.wait(2)
        
        # 6. 정리
        self.play(FadeOut(relation_title), FadeOut(rational_def), 
                FadeOut(circle1), FadeOut(circle2),
                FadeOut(label1), FadeOut(label2),
                FadeOut(rational_examples),
                FadeOut(repeating_title), FadeOut(repeating_examples),
                FadeOut(non_repeating_title), FadeOut(non_repeating_examples),
                FadeOut(intersection_box),
                FadeOut(conclusion))

    def conclusion(self):
        final_title = Text("순환소수는 모두 분수로 표현할 수 있어요!", font_size=50, color=BLUE)
        #final_subtitle = Text("수학은 아름답습니다 ✨", font_size=40, color=YELLOW)
        
        #final_title.move_to(UP * 1)
        #final_subtitle.next_to(final_title, DOWN)
        
        stars = VGroup()
        for i in range(50):
            star = Dot(np.array([
                np.random.uniform(-7, 7),
                np.random.uniform(-4, 4),
                0
            ]), color=WHITE, radius=0.05)
            stars.add(star)
        
        self.play(FadeIn(stars))
        #self.play(Write(final_title), run_time=2)
        #self.play(Write(final_subtitle), run_time=2)
        
        #self.play(FadeOut(final_title), FadeOut(final_subtitle), FadeOut(stars))
        self.play(FadeOut(final_title), FadeOut(stars))
        self.wait(1)