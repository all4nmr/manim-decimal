from manim import *
import numpy as np

class PracticeProblems(ThreeDScene):
    def construct(self):
        self.problem_1()
        self.problem_2()
        self.problem_3()
        self.problem_4()
        self.problem_5()
        self.problem_6()
        self.final_quiz()
    
    def problem_1(self):
        title = Text("연습문제 1", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # ★ 한글은 Text, 수식은 MathTex ★
        p1 = MathTex(r"0.\dot{3}", font_size=40, color=YELLOW)
        p2 = Text(" 를 분수로 나타내시오.", font_size=40, color=WHITE)
        problem = VGroup(p1, p2)
        problem.arrange(RIGHT, buff=0.1)
        problem.move_to(UP * 1.5)
        self.play(Write(problem))
        
        step1 = MathTex(r"x = 0.\dot{3}", font_size=40)
        step2 = MathTex(r"10x = 3.\dot{3}", font_size=40)
        step3 = MathTex(r"10x - x = 3.\dot{3} - 0.\dot{3}", font_size=40)
        step4 = MathTex(r"9x = 3", font_size=40)
        step5 = MathTex(r"x = \frac{3}{9} = \frac{1}{3}", font_size=40, color=YELLOW)
        
        steps = VGroup(step1, step2, step3, step4, step5)
        steps.arrange(DOWN, buff=0.4)
        steps.next_to(problem, DOWN, buff=0.5)
        
        for step in steps:
            self.play(Write(step))
            self.wait(0.5)
        
        answer_box = SurroundingRectangle(step5, color=YELLOW, buff=0.2)
        self.play(Create(answer_box))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(problem), FadeOut(steps), FadeOut(answer_box))
    
    def problem_2(self):
        title = Text("연습문제 2", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        p1 = MathTex(r"0.\dot{2}\dot{7}", font_size=40, color=YELLOW)
        p2 = Text(" 를 분수로 나타내시오.", font_size=40, color=WHITE)
        problem = VGroup(p1, p2)
        problem.arrange(RIGHT, buff=0.1)
        problem.move_to(UP * 1.5)
        self.play(Write(problem))
        
        step1 = MathTex(r"x = 0.\dot{2}\dot{7}", font_size=40)
        step2 = MathTex(r"100x = 27.\dot{2}\dot{7}", font_size=40)
        step3 = MathTex(r"100x - x = 27.\dot{2}\dot{7} - 0.\dot{2}\dot{7}", font_size=40)
        step4 = MathTex(r"99x = 27", font_size=40)
        step5 = MathTex(r"x = \frac{27}{99} = \frac{3}{11}", font_size=40, color=YELLOW)
        
        steps = VGroup(step1, step2, step3, step4, step5)
        steps.arrange(DOWN, buff=0.4)
        steps.next_to(problem, DOWN, buff=0.5)
        
        for step in steps:
            self.play(Write(step))
            self.wait(0.5)
        
        answer_box = SurroundingRectangle(step5, color=YELLOW, buff=0.2)
        self.play(Create(answer_box))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(problem), FadeOut(steps), FadeOut(answer_box))
    
    def problem_3(self):
        title = Text("연습문제 3", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        p1 = MathTex(r"0.\dot{2}\dot{3}", font_size=40, color=YELLOW)
        p2 = Text(" 를 분수로 나타내시오.", font_size=40, color=WHITE)
        problem = VGroup(p1, p2)
        problem.arrange(RIGHT, buff=0.1)
        problem.move_to(UP * 1.5)
        self.play(Write(problem))
        
        step1 = MathTex(r"x = 0.\dot{2}\dot{3}", font_size=40)
        step2 = MathTex(r"100x = 23.\dot{2}\dot{3}", font_size=40)
        step3 = MathTex(r"100x - x = 23.\dot{2}\dot{3} - 0.\dot{2}\dot{3}", font_size=40)
        step4 = MathTex(r"99x = 23", font_size=40)
        step5 = MathTex(r"x = \frac{23}{99}", font_size=40, color=YELLOW)
        
        steps = VGroup(step1, step2, step3, step4, step5)
        steps.arrange(DOWN, buff=0.4)
        steps.next_to(problem, DOWN, buff=0.5)
        
        for step in steps:
            self.play(Write(step))
            self.wait(0.5)
        
        answer_box = SurroundingRectangle(step5, color=YELLOW, buff=0.2)
        self.play(Create(answer_box))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(problem), FadeOut(steps), FadeOut(answer_box))
    
    def problem_4(self):
        title = Text("연습문제 4", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        p1 = MathTex(r"\frac{5}{6}", font_size=40, color=WHITE)
        p2 = Text(" 를 순환소수로 나타내시오.", font_size=40, color=WHITE)
        problem = VGroup(p1, p2)
        problem.arrange(RIGHT, buff=0.1)
        problem.move_to(UP * 1.5)
        self.play(Write(problem))
        
        step1 = MathTex(r"\frac{5}{6} = 0.8333...", font_size=40, color=WHITE)
        step1.next_to(problem, DOWN, buff=0.5)
        self.play(Write(step1))
        self.wait(0.5)
        
        step2 = MathTex(r"\frac{5}{6} = 0.8\dot{3}", font_size=45, color=YELLOW)
        step2.next_to(step1, DOWN, buff=0.5)
        self.play(Write(step2))
        
        step3 = MathTex(r"0.8\dot{3} = \frac{83-8}{90} = \frac{75}{90} = \frac{5}{6}", font_size=35, color=GREEN)
        step3.next_to(step2, DOWN, buff=0.5)
        self.play(Write(step3))
        
        answer_box = SurroundingRectangle(step2, color=YELLOW, buff=0.2)
        self.play(Create(answer_box))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(problem), FadeOut(step1), FadeOut(step2), 
                  FadeOut(step3), FadeOut(answer_box))
    
    def problem_5(self):
        title = Text("연습문제 5", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        p1 = MathTex(r"0.\dot{3}", font_size=40, color=YELLOW)
        p2 = Text(" 와 0.33 중 어떤 수가 더 큰가?", font_size=40, color=WHITE)
        problem = VGroup(p1, p2)
        problem.arrange(RIGHT, buff=0.1)
        problem.move_to(UP * 1.5)
        self.play(Write(problem))
        
        left = MathTex(r"0.\dot{3} = \frac{1}{3} \approx 0.333...", font_size=40, color=YELLOW)
        left.next_to(problem, DOWN, buff=0.5)
        self.play(Write(left))
        self.wait(0.5)
        
        right = MathTex(r"0.33 = \frac{33}{100} = 0.33", font_size=40, color=GREEN)
        right.next_to(left, DOWN, buff=0.3)
        self.play(Write(right))
        self.wait(0.5)
        
        compare = MathTex(r"\frac{1}{3} > \frac{33}{100}", font_size=45, color=RED)
        compare.next_to(right, DOWN, buff=0.5)
        self.play(Write(compare))
        
        c1 = MathTex(r"\therefore 0.\dot{3}", font_size=40, color=YELLOW)
        c2 = Text(" 이 더 크다!", font_size=40, color=YELLOW)
        conclusion = VGroup(c1, c2)
        conclusion.arrange(RIGHT, buff=0.1)
        conclusion.next_to(compare, DOWN, buff=0.3)
        self.play(Write(conclusion))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(problem), FadeOut(left), FadeOut(right), 
                  FadeOut(compare), FadeOut(conclusion))
    
    def problem_6(self):
        title = Text("연습문제 6 (심화)", font_size=45, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        p1 = MathTex(r"0.\dot{1}\dot{2}\dot{3}", font_size=40, color=YELLOW)
        p2 = Text(" + ", font_size=40, color=WHITE)
        p3 = MathTex(r"0.\dot{4}\dot{5}\dot{6}", font_size=40, color=YELLOW)
        p4 = Text(" = ?", font_size=40, color=WHITE)
        problem = VGroup(p1, p2, p3, p4)
        problem.arrange(RIGHT, buff=0.1)
        problem.move_to(UP * 1.5)
        self.play(Write(problem))
        
        step1 = MathTex(r"0.\dot{1}\dot{2}\dot{3} = \frac{123}{999} = \frac{41}{333}", font_size=35)
        step1.next_to(problem, DOWN, buff=0.5)
        self.play(Write(step1))
        self.wait(0.5)
        
        step2 = MathTex(r"0.\dot{4}\dot{5}\dot{6} = \frac{456}{999} = \frac{152}{333}", font_size=35)
        step2.next_to(step1, DOWN, buff=0.3)
        self.play(Write(step2))
        self.wait(0.5)
        
        step3 = MathTex(r"\frac{41}{333} + \frac{152}{333} = \frac{193}{333}", font_size=40, color=YELLOW)
        step3.next_to(step2, DOWN, buff=0.5)
        self.play(Write(step3))
        self.wait(0.5)
        
        step4 = MathTex(r"\frac{193}{333} = 0.\dot{5}\dot{7}\dot{9}", font_size=45, color=GREEN)
        step4.next_to(step3, DOWN, buff=0.5)
        self.play(Write(step4))
        
        answer_box = SurroundingRectangle(step4, color=GREEN, buff=0.2)
        self.play(Create(answer_box))
        
        self.wait(2)
        self.play(FadeOut(title), FadeOut(problem), FadeOut(step1), FadeOut(step2), 
                  FadeOut(step3), FadeOut(step4), FadeOut(answer_box))
    
    def final_quiz(self):
        title = Text("🎯 실력 확인 문제", font_size=50, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        q1 = VGroup(MathTex(r"1. \ 0.\dot{7}", font_size=35, color=WHITE), Text(" = ?", font_size=35, color=WHITE))
        q1.arrange(RIGHT, buff=0.05)
        
        q2 = VGroup(MathTex(r"2. \ 0.\dot{3}\dot{6}", font_size=35, color=WHITE), Text(" = ?", font_size=35, color=WHITE))
        q2.arrange(RIGHT, buff=0.05)
        
        q3 = VGroup(MathTex(r"3. \ 0.1\dot{2}", font_size=35, color=WHITE), Text(" = ?", font_size=35, color=WHITE))
        q3.arrange(RIGHT, buff=0.05)
        
        q4 = MathTex(r"4. \ \frac{7}{9} = ?", font_size=35, color=WHITE)
        
        q5 = VGroup(MathTex(r"5. \ 0.\dot{9}", font_size=35, color=WHITE), Text(" = ?", font_size=35, color=WHITE))
        q5.arrange(RIGHT, buff=0.05)
        
        problems = VGroup(q1, q2, q3, q4, q5)
        problems.arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        problems.move_to(ORIGIN)
        
        self.play(Write(problems))
        self.wait(1)
        
        answers = VGroup(
            MathTex(r"0.\dot{7} = \frac{7}{9}", font_size=30, color=GREEN),
            MathTex(r"0.\dot{3}\dot{6} = \frac{36}{99} = \frac{4}{11}", font_size=30, color=GREEN),
            MathTex(r"0.1\dot{2} = \frac{12-1}{90} = \frac{11}{90}", font_size=30, color=GREEN),
            MathTex(r"\frac{7}{9} = 0.\dot{7}", font_size=30, color=GREEN),
            MathTex(r"0.\dot{9} = 1", font_size=30, color=GREEN),
        )
        answers.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        answers.next_to(problems, RIGHT, buff=0.8)
        
        for answer in answers:
            self.play(FadeIn(answer), run_time=0.5)
            self.wait(0.5)
        
        self.wait(2)
        
        #congrats = Text("🎉 잘했어요! 모두 맞혔네요!", font_size=45, color=YELLOW)
        #congrats.next_to(problems, DOWN, buff=1.0)
        #self.play(Write(congrats))
        
        #self.play(congrats.animate.scale(1.2), run_time=0.5)
        #self.play(congrats.animate.scale(1/1.2), run_time=0.5)
        
        #self.wait(2)
        #self.play(FadeOut(title), FadeOut(problems), FadeOut(answers), FadeOut(congrats))