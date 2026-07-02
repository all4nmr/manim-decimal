from manim import *
import numpy as np

class DecimalNthPlace(Scene):
    """소수점 아래 n번째 자리 찾기 - 씬 5"""
    
    def construct(self):
        title = Text("소수점 아래 n번째 자리 구하기", font="Apple SD Gothic Neo", font_size=46, color=PURPLE_B)
        title.to_edge(UP, buff=0.5)
        
        self.play(Write(title))
        
        # 문제 예시 1: 1/7의 소수점 아래 10번째 자리
        problem1 = Text("문제: 1/7 = 0.1428571428...에서", font="Apple SD Gothic Neo", font_size=28)
        problem1.shift(UP * 2)
        
        question = Text("소수점 아래 10번째 자리는?", font="Apple SD Gothic Neo", font_size=32, color=YELLOW)
        question.next_to(problem1, DOWN, buff=0.3)
        
        self.play(Write(problem1), Write(question))
        
        # 순환 패턴 표시
        cycle_text = Text("순환하는 숫자: 1 4 2 8 5 7", font="Apple SD Gothic Neo", font_size=30, color=BLUE_B)
        cycle_text.next_to(question, DOWN, buff=0.5)
        
        # 각 자리에 번호 매기기
        positions = []
        for i in range(1, 13):
            pos = Text(str(i), font="Apple SD Gothic Neo", font_size=24, color=GREY_A)
            digit = Text(["1", "4", "2", "8", "5", "7"][(i-1) % 6], 
                        font="Apple SD Gothic Neo", font_size=28, color=RED_B if i == 10 else WHITE)
            group = VGroup(pos, digit).arrange(DOWN, buff=0.1)
            group.move_to(UP * 0.5 + RIGHT * (i - 7) * 0.8)
            positions.append(group)
        
        self.play(Write(cycle_text))
        for pos in positions[:6]:
            self.play(FadeIn(pos, shift=UP))
        
        self.wait(1)
        
        # 해결 방법 설명
        for pos in positions[6:]:
            self.play(FadeIn(pos, shift=UP))
        
        # 10번째 자리 강조 (노란색 원)
        highlight = Circle(radius=0.5, color=YELLOW)
        highlight.move_to(positions[9][1].get_center())
        positions[9][1].set_color(YELLOW)
        
        answer = Text("답: 10번째 자리 = (10-1) mod 6 + 1 = 4번째 자리 = 2", 
                     font="Apple SD Gothic Neo", font_size=24, color=GREEN_B)
        answer.shift(DOWN * 2)
        
        self.play(Create(highlight))
        self.play(Write(answer))
        
        self.wait(1.5)
        
        # 다른 예시들
        self.play(FadeOut(VGroup(*positions), problem1, question, cycle_text, highlight, answer))
        
        examples_title = Text("다른 예시들", font="Apple SD Gothic Neo", font_size=34, color=ORANGE)
        examples_title.to_edge(UP, buff=0.7)
        
        # 예시 1: 1/13
        ex1_frac = Text("1/13 = 0.076923...", font="Apple SD Gothic Neo", font_size=28, color=BLUE_B)
        ex1_problem = Text("4번째 자리?", font="Apple SD Gothic Neo", font_size=26, color=YELLOW)
        ex1_answer = Text("답: 4번째 자리 = 9", font="Apple SD Gothic Neo", font_size=24, color=GREEN_B)
        
        ex1_group = VGroup(ex1_frac, ex1_problem, ex1_answer).arrange(DOWN, buff=0.3)
        ex1_group.shift(UP * 1)
        
        # 예시 2: 1/11
        ex2_frac = Text("1/11 = 0.090909...", font="Apple SD Gothic Neo", font_size=28, color=BLUE_B)
        ex2_problem = Text("7번째 자리?", font="Apple SD Gothic Neo", font_size=26, color=YELLOW)
        ex2_answer = Text("답: 7번째 자리 = 0", font="Apple SD Gothic Neo", font_size=24, color=GREEN_B)
        
        ex2_group = VGroup(ex2_frac, ex2_problem, ex2_answer).arrange(DOWN, buff=0.3)
        ex2_group.shift(DOWN * 0.5)
        
        self.play(Write(examples_title), FadeIn(ex1_group, shift=UP))
        self.wait(1)
        self.play(FadeIn(ex2_group, shift=UP))
        
        self.wait(2)


if __name__ == "__main__":
    pass