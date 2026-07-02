from manim import *
import numpy as np

class RecurringDecimalIntro(Scene):
    """순환소수 개념 소개 - 씬 3"""
    
    def construct(self):
        # 타이틀
        title = Text("순환소수 (Recurring Decimal)", font="Apple SD Gothic Neo", font_size=50, color=ORANGE)
        title.to_edge(UP, buff=0.7)
        
        # 순환소수란?
        def_box = RoundedRectangle(width=12, height=2.5, corner_radius=0.3, color=RED_B)
        
        what_is = Text("한 자리 또는 여러 자리가 반복되어 나타나는 소수", 
                      font="Apple SD Gothic Neo", font_size=28, color=WHITE)
        what_is.next_to(def_box.get_top() + DOWN * 0.3, DOWN)
        
        # 표시법
        notation1 = Text("표시법 1: 0.333... = 0.3", font="Apple SD Gothic Neo", font_size=26, color=YELLOW)
        notation1.next_to(what_is, DOWN, buff=0.3)
        
        notation2 = Text("표시법 2: 0.142857142857... = 0.̅1̅4̅2̅8̅5̅7̅", 
                        font="Apple SD Gothic Neo", font_size=26, color=YELLOW)
        notation2.next_to(notation1, DOWN, buff=0.3)
        
        self.play(Write(title), Create(def_box), Write(what_is))
        self.play(FadeIn(notation1, shift=UP), FadeIn(notation2, shift=UP))
        
        # 순환소수 예시들 (애니메이션으로 보여줌)
        self.wait(1)
        
        examples_title = Text("예시: 순환소수 5가지", font="Apple SD Gothic Neo", font_size=32, color=GREEN_B)
        examples_title.to_edge(DOWN, buff=2)
        
        self.play(Write(examples_title))
        
        # 순환소수 예시들
        recur_examples = [
            ("1/3", "0.333..."),
            ("2/3", "0.666..."),
            ("1/6", "0.1666..."),
            ("1/7", "0.1428571428..."),
            ("1/9", "0.111..."),
        ]
        
        for i, (frac, dec) in enumerate(recur_examples):
            frac_mob = Text(frac, font="Apple SD Gothic Neo", font_size=36, color=BLUE_B)
            arrow = Text("→", font="Apple SD Gothic Neo", font_size=36, color=WHITE)
            dec_mob = Text(dec, font="Apple SD Gothic Neo", font_size=36, color=PURPLE_B)
            
            group = VGroup(frac_mob, arrow, dec_mob).arrange(RIGHT, buff=0.5)
            group.move_to(DOWN * (1 - i * 0.6))
            
            self.play(FadeIn(group, shift=UP))
            self.wait(0.5)
        
        self.wait(2)


class RecurringDecimalPattern(Scene):
    """순환소수 패턴 분석 - 씬 4"""
    
    def construct(self):
        title = Text("순환소수의 패턴 찾기!", font="Apple SD Gothic Neo", font_size=48, color=TEAL)
        title.to_edge(UP, buff=0.5)
        
        # 1/7의 순환패턴 상세 분석
        self.play(Write(title))
        
        # 분자를 점점 증가시키며 1/7 분석
        denominator = Text("1/7", font="Apple SD Gothic Neo", font_size=44, color=RED_B)
        denominator.shift(UP * 2.5)
        
        division_viz = Text("1.000000 ÷ 7 = 0.14285714285...", font="Apple SD Gothic Neo", font_size=36)
        division_viz.next_to(denominator, DOWN, buff=0.5)
        
        self.play(Write(denominator), Write(division_viz))
        
        # 순환 부분 강조
        cycle_digits = ["1", "4", "2", "8", "5", "7"]
        cycle_mobs = []
        
        for d in cycle_digits:
            mob = Text(d, font="Apple SD Gothic Neo", font_size=40, color=YELLOW)
            cycle_mobs.append(mob)
        
        # 원 모양으로 배치
        circle_radius = 2
        for i, mob in enumerate(cycle_mobs):
            angle = i * TAU / len(cycle_mobs) - PI/2
            mob.move_to(RIGHT * circle_radius * np.cos(angle) + UP * circle_radius * np.sin(angle))
        
        cycle_title = Text("순환하는 6자리!", font="Apple SD Gothic Neo", font_size=28, color=ORANGE)
        cycle_title.shift(DOWN * 2.5)
        
        self.play(Write(cycle_title))
        
        # 원 그리기
        circle = Circle(radius=circle_radius, color=GREEN_B)
        self.play(Create(circle))
        
        # 각 숫자가 동그라미에 들어가는 애니메이션
        for mob in cycle_mobs:
            self.play(FadeIn(mob, scale=1.5))
        
        # 화살표로 연결
        arrows = []
        for i in range(len(cycle_mobs)):
            next_i = (i + 1) % len(cycle_mobs)
            arrow = ArcBetweenPoints(cycle_mobs[i].get_center(), cycle_mobs[next_i].get_center(),
                                   angle=TAU/len(cycle_mobs), color=BLUE_B, stroke_width=3)
            arrows.append(arrow)
        
        for arrow in arrows:
            self.play(Create(arrow), run_time=0.3)
        
        self.wait(1)
        
        # 다른 순환소수 예시들
        other_title = Text("다른 순환소수들", font="Apple SD Gothic Neo", font_size=32, color=PURPLE_B)
        other_title.to_edge(DOWN, buff=0.3)
        
        other_examples = [
            ("1/3", "0.3", "한 자리 순환"),
            ("1/6", "0.16", "일부 유한 + 순환"),
            ("1/11", "0.09", "두 자리 순환"),
        ]
        
        for i, (frac, dec, desc) in enumerate(other_examples):
            frac_mob = Text(f"{frac} = {dec}", font="Apple SD Gothic Neo", font_size=24, color=BLUE_B)
            desc_mob = Text(desc, font="Apple SD Gothic Neo", font_size=20, color=GREY)
            group = VGroup(frac_mob, desc_mob).arrange(RIGHT, buff=0.5)
            group.next_to(other_title, DOWN, buff=0.3 + i * 0.5)
            self.play(FadeIn(group, shift=UP))
        
        self.wait(2)


if __name__ == "__main__":
    pass