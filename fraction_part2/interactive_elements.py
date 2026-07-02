from manim import *
import numpy as np

class InteractiveRepeatingDecimal(ThreeDScene):
    def construct(self):
        # 숫자 슬라이더를 통한 순환소수 변환
        self.slider_demo()
        self.number_line_demo()
        self.fraction_animation()
        self.pattern_recognition()
    
    def slider_demo(self):
        title = Text("순환소수 → 분수 변환기", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 슬라이더 생성
        slider = Rectangle(width=6, height=0.1, color=WHITE)
        slider.move_to(ORIGIN + DOWN * 0.5)
        
        # 슬라이더 포인트
        pointer = Triangle(color=YELLOW, fill_opacity=1)
        pointer.scale(0.3)
        pointer.rotate(PI/2)
        pointer.move_to(slider.get_left() + RIGHT * 3)
        
        # 숫자 표시
        numbers = VGroup()
        for i in range(11):
            num = Text(str(i), font_size=20, color=WHITE)
            num.move_to(slider.get_left() + RIGHT * (i * 0.6))
            numbers.add(num)
        
        # 선택된 숫자 표시 (점 표기법)
        selected = MathTex("0.\\dot{3}", font_size=40, color=YELLOW)
        selected.next_to(slider, UP, buff=0.5)
        
        self.play(FadeIn(slider), FadeIn(numbers))
        self.play(FadeIn(pointer), FadeIn(selected))
        
        # 슬라이더 움직임
        positions = [0, 0.6, 1.2, 1.8, 2.4, 3.0, 3.6, 4.2, 4.8, 5.4, 6.0]
        decimals = ["0.\\dot{0}", "0.\\dot{1}", "0.\\dot{2}", "0.\\dot{3}", 
                   "0.\\dot{4}", "0.\\dot{5}", "0.\\dot{6}", "0.\\dot{7}", 
                   "0.\\dot{8}", "0.\\dot{9}", "0.\\dot{1}\\dot{0}"]
        fractions = ["0", "\\frac{1}{9}", "\\frac{2}{9}", "\\frac{1}{3}", 
                    "\\frac{4}{9}", "\\frac{5}{9}", "\\frac{2}{3}", "\\frac{7}{9}", 
                    "\\frac{8}{9}", "1", "\\frac{10}{99}"]
        
        for i in range(1, 8):
            self.play(
                pointer.animate.move_to(slider.get_left() + RIGHT * positions[i]),
                run_time=0.5
            )
            
            # 선택된 값 업데이트
            new_selected = MathTex(decimals[i], "=", fractions[i], font_size=40, color=YELLOW)
            new_selected.next_to(slider, UP, buff=0.5)
            
            self.play(FadeOut(selected), FadeIn(new_selected))
            selected = new_selected
            
            if i == 3:  # 0.333... = 1/3 강조
                self.play(selected.animate.scale(1.2), run_time=0.3)
                self.play(selected.animate.scale(1/1.2), run_time=0.3)
            
            self.wait(0.5)
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(slider), FadeOut(pointer), 
                  FadeOut(numbers), FadeOut(selected))
    
    def number_line_demo(self):
        # 수직선에서 순환소수 위치 표시 (점 표기법)
        title = Text("수직선에서의 순환소수", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 수직선
        number_line = Line(LEFT * 5, RIGHT * 5, color=WHITE)
        number_line.move_to(ORIGIN + DOWN * 0.5)
        
        # 눈금
        ticks = VGroup()
        labels = VGroup()
        for i in range(-4, 5):
            tick = Line(UP * 0.2, DOWN * 0.2, color=WHITE)
            tick.move_to(number_line.get_left() + RIGHT * (i + 4) * 1.2)
            ticks.add(tick)
            
            label = Text(str(i), font_size=20, color=WHITE)
            label.next_to(tick, DOWN)
            labels.add(label)
        
        # 0.333... 위치 표시 (점 표기법)
        pos_333 = Dot(number_line.get_left() + RIGHT * 5.2, color=YELLOW, radius=0.1)
        label_333 = MathTex("0.\\dot{3}", font_size=30, color=YELLOW)
        label_333.next_to(pos_333, UP)
        
        # 0.666... 위치 표시 (점 표기법)
        pos_666 = Dot(number_line.get_left() + RIGHT * 5.6, color=GREEN, radius=0.1)
        label_666 = MathTex("0.\\dot{6}", font_size=30, color=GREEN)
        label_666.next_to(pos_666, UP)
        
        # 1/3, 2/3 위치 표시
        pos_13 = Dot(number_line.get_left() + RIGHT * 5.2, color=YELLOW, radius=0.05)
        label_13 = MathTex("\\frac{1}{3}", font_size=30, color=YELLOW)
        label_13.next_to(pos_13, DOWN)
        
        pos_23 = Dot(number_line.get_left() + RIGHT * 5.6, color=GREEN, radius=0.05)
        label_23 = MathTex("\\frac{2}{3}", font_size=30, color=GREEN)
        label_23.next_to(pos_23, DOWN)
        
        self.play(Create(number_line), Create(ticks), Write(labels))
        self.play(FadeIn(pos_333), FadeIn(label_333))
        self.play(FadeIn(pos_13), FadeIn(label_13))
        self.wait(0.5)
        self.play(FadeIn(pos_666), FadeIn(label_666))
        self.play(FadeIn(pos_23), FadeIn(label_23))
        
        # 연결선
        line1 = DashedLine(pos_333, pos_13, color=YELLOW)
        line2 = DashedLine(pos_666, pos_23, color=GREEN)
        self.play(Create(line1), Create(line2))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(number_line), FadeOut(ticks), 
                  FadeOut(labels), FadeOut(pos_333), FadeOut(label_333), 
                  FadeOut(pos_13), FadeOut(label_13), FadeOut(pos_666), 
                  FadeOut(label_666), FadeOut(pos_23), FadeOut(label_23),
                  FadeOut(line1), FadeOut(line2))
    
    def fraction_animation(self):
        # 분수 변환 애니메이션 (점 표기법)
        title = Text("분수로 변환하기", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 0.142857... = 1/7 (점 표기법: 0.1̇42857̇)
        example = MathTex("0.\\dot{1}4285\\dot{7}", font_size=50, color=YELLOW)
        example.move_to(UP * 2)
        self.play(Write(example))
        
        # 변환 과정
        steps = [
            MathTex("x = 0.\\dot{1}4285\\dot{7}", font_size=40),
            MathTex("1000000x = 142857.\\dot{1}4285\\dot{7}", font_size=40),
            MathTex("1000000x - x = 142857", font_size=40),
            MathTex("999999x = 142857", font_size=40),
            MathTex("x = \\frac{142857}{999999}", font_size=40),
            MathTex("x = \\frac{1}{7}", font_size=45, color=GREEN)
        ]
        
        steps_group = VGroup(*steps)
        steps_group.arrange(DOWN, buff=0.4)
        steps_group.next_to(example, DOWN, buff=0.3)
        
        # 화살표로 변환 과정 표시
        arrows = VGroup()
        for i in range(len(steps)-1):
            arrow = Arrow(steps[i].get_bottom(), steps[i+1].get_top(), color=BLUE, buff=0.1)
            arrows.add(arrow)
        
        self.play(Write(steps[0]))
        self.wait(0.5)
        
        for i in range(1, len(steps)):
            self.play(Write(arrows[i-1]), Write(steps[i]))
            self.wait(0.5)
        
        # 최종 결과 강조
        self.play(steps[-1].animate.scale(1.3), run_time=0.5)
        self.play(steps[-1].animate.scale(1/1.3), run_time=0.5)
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(example), FadeOut(steps_group), FadeOut(arrows))
    
    def pattern_recognition(self):
        title = Text("순환소수의 패턴 찾기", font_size=40, color=BLUE)
        title.to_edge(UP, buff=0.6)
        self.play(Write(title))
        
        patterns = VGroup()
        pattern_data = [
            (r"0.\dot{1}", r"\frac{1}{9}", BLUE),
            (r"0.\dot{2}", r"\frac{2}{9}", GREEN),
            (r"0.\dot{3}", r"\frac{1}{3}", YELLOW),
            (r"0.\dot{4}", r"\frac{4}{9}", ORANGE),
            (r"0.\dot{5}", r"\frac{5}{9}", RED),
            (r"0.\dot{6}", r"\frac{2}{3}", PURPLE),
            (r"0.\dot{7}", r"\frac{7}{9}", TEAL),
            (r"0.\dot{8}", r"\frac{8}{9}", PINK),
            (r"0.\dot{9}", r"1", GOLD)
        ]
        
        # ★ 3x3 그리드로 배치 (제목과 안 겹치게) ★
        for i, (decimal, fraction, color) in enumerate(pattern_data):
            row = i // 3
            col = i % 3
            
            decimal_tex = MathTex(decimal, font_size=35, color=color)
            eq = MathTex("=", font_size=35, color=WHITE)
            fraction_tex = MathTex(fraction, font_size=35, color=color)
            
            group = VGroup(decimal_tex, eq, fraction_tex)
            group.arrange(RIGHT, buff=0.1)
            # ★ y 좌표를 1.5에서 0.5로 내림 ★
            group.move_to(2.2 * np.array([col - 1, -row + 0.8, 0]))
            patterns.add(group)
        
        # ★ 그리드 라인 없이 바로 표시 (깔끔하게) ★
        self.play(Write(patterns))
        
        # 패턴 강조 - 0.999... = 1
        special = patterns[8]
        self.play(special.animate.scale(1.3), run_time=0.5)
        self.play(special.animate.scale(1/1.3), run_time=0.5)
        
        box = SurroundingRectangle(special, color=GOLD, buff=0.2)
        self.play(Create(box))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(patterns), FadeOut(box))