"""Section 2 (no calculator), questions 38 to 48 of the real-style exam.
Every correct answer and every wrong choice is checked with numeric asserts."""
from real_common import *

QS = []


def tbl(rows):
    """Small HTML table: rows = [(label, [values...]), ...]."""
    h = '<div class="tblwrap"><table style="max-width:420px;text-align:center">'
    for i, (lab, vals) in enumerate(rows):
        cell = 'th' if i == 0 else 'td'
        h += '<tr><' + cell + '><b>' + lab + '</b></' + cell + '>' + ''.join('<' + cell + ' style="text-align:center">' + str(v) + '</' + cell + '>' for v in vals) + '</tr>'
    return h + '</table></div>'


# ---------- 38. Circle tangent to the y-axis ----------
h, k = -5, 2
r = abs(h); ok(r * r, 25)
on = lambda x, y, hh, kk, rr2: abs((x - hh) ** 2 + (y - kk) ** 2 - rr2) < 1e-9
assert on(0, 2, h, k, 25)                      # touches the y-axis at (0, 2)
assert not any(on(0, y / 100, h, k, 25) for y in range(-2000, 2000) if y != 200)  # only one touching point
ok(k * k, 4); ok(h * h + k * k, 29)            # wrong radii: distance to x-axis, distance to origin
assert not on(0, 2, h, k, 4) and not on(0, 2, h, k, 29) and not on(0, 2, h, k, 5)
assert not on(0, 2, 5, -2, 25)                 # sign slip on the center
ok(abs(-3), 3)                                 # twin: center (4, -3) tangent to x-axis, r = 3
QS.append(mc(2, 'GEO', 'Circle tangent to an axis',
    'A circle has center ' + m('(-5,\\ 2)') + ' and is tangent to the y-axis. Which is an equation of the circle?',
    [m('(x+5)^2+(y-2)^2=25'), m('(x+5)^2+(y-2)^2=4'), m('(x-5)^2+(y+2)^2=25'), m('(x+5)^2+(y-2)^2=29'), m('(x+5)^2+(y-2)^2=5')],
    'Tangent to the y-axis means the circle just touches the line x = 0. How far is the center from x = 0?',
    'Picture a coin lying on a table, pushed up against a wall. It touches the wall at exactly one spot. The radius is the distance from the middle of the coin straight across to the wall.',
    dict(type='graph', x=[-1, 9], y=[-8, 2], gx=1, gy=1, params=[dict(n='r', l='radius r', min=1, max=5, s=0.5, v=1.5)],
         fns=[dict(f='-3+sqrt(p.r*p.r-(x-4)**2)', c='--force'), dict(f='-3-sqrt(p.r*p.r-(x-4)**2)', c='--force')],
         pts=[dict(x=4, y=-3, l='center (4, −3)', c='--ke')],
         read="'radius = '+nf(p.r,1)+'. Top of the circle is at y = '+nf(-3+p.r,1)+'.'+(abs(p.r-3)<1e-9?" + YES + "It just touches the x-axis: tangent!</b>':(p.r<3?' It does not reach the x-axis yet.':' It cuts through the x-axis.'))",
         tip='The center is 3 below the x-axis. Grow the radius until the top of the circle just kisses the x-axis.'),
    'A circle has center ' + m('(4,\\ -3)') + ' and is tangent to the x-axis. Write its equation.',
    [('Tangent to the x-axis: the circle touches the line y = 0.', ''),
     ('Distance from the center straight up to y = 0 is the size of the y value.', m('r=|-3|=3')),
     ('Plug into the circle form. Minus a negative becomes plus.', m('(x-4)^2+(y-(-3))^2=3^2')),
     ('Clean it up.', m('(x-4)^2+(y+3)^2=9'))],
    m('(x-4)^2+(y+3)^2=9'),
    [('The y-axis is the line x = 0. The center is at x = −5, so it is 5 away: ' + m('r=|-5|=5') + '.', 'Tangent to the y-axis uses the x value of the center.'),
     ('Equation: ' + m('(x-(-5))^2+(y-2)^2=5^2') + ', so ' + m('(x+5)^2+(y-2)^2=25'), 'r² = 4 used the distance to the x-axis (|2|). (x − 5)² + (y + 2)² flipped the signs of the center. r² = 29 used the distance to the origin (25 + 4). r² = 5 forgot to square the radius.')],
    K_CIR, E_CIR))

# ---------- 39. Vertex of a downward parabola ----------
f39 = lambda x: -3 * x * x + 12 * x - 5
ok(-12 / (2 * -3), 2); ok(f39(2), 7)
ok(max(f39(i / 1000) for i in range(-5000, 9000)), 7)        # really the maximum
assert f39(2.5) < 7 and f39(1.5) < 7                            # opens down, so 7 is not a minimum
ok(f39(-2), -41); ok(f39(0), -5); ok(-3 * 2 ** 2 - 5, -17)
g39 = lambda x: -2 * x * x - 8 * x + 3
ok(-(-8) / (2 * -2), -2); ok(g39(-2), 11)
QS.append(mc(2, 'REP', 'Parabola: vertex and axis of symmetry',
    'Which statement is true about the graph of ' + m('f(x)=-3x^2+12x-5') + '?',
    ['axis of symmetry ' + m('x=2') + ', maximum value 7',
     'axis of symmetry ' + m('x=2') + ', minimum value 7',
     'axis of symmetry ' + m('x=-2') + ', maximum value ' + m('-41'),
     'axis of symmetry ' + m('x=0') + ', maximum value ' + m('-5'),
     'axis of symmetry ' + m('x=2') + ', maximum value ' + m('-17')],
    'The axis is x = −b ÷ (2a). Put that x back into f to get the height of the vertex. a is negative, so does it open up or down?',
    'Throw a ball: it goes up, reaches its highest point, then comes down. A parabola with a negative number in front of x² is that ball. The top point is the vertex, and the axis is the straight line through the top.',
    dict(type='graph', x=[-6, 2], y=[-10, 14], gx=1, gy=2, fns=[dict(f='-2*x*x-8*x+3', c='--force')], vl=[dict(x=-2, l='axis x = −2', c='--ke')], trace=dict(v=0, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': f(x) = '+nf(v[0],3)+(abs(x+2)<0.01?" + YES + "the top: 11</b>':'')",
         tip='Slide x left and right. The height is biggest at x = −2, right on the dashed axis.'),
    'Find the axis of symmetry and the vertex of ' + m('g(x)=-2x^2-8x+3') + '.',
    [('Read a and b.', m('a=-2,\\ b=-8')),
     ('Axis: x = −b ÷ (2a).', m(r'x=\frac{-(-8)}{2(-2)}=\frac{8}{-4}=-2')),
     ('Put x = −2 back in. Square first: (−2)² = 4.', m('g(-2)=-2(4)-8(-2)+3=-8+16+3=11')),
     ('a is negative, so the parabola opens DOWN and 11 is the maximum.', 'vertex ' + m('(-2,\\ 11)'))],
    'axis ' + m('x=-2') + ', maximum value 11',
    [('Axis: ' + m(r'x=\frac{-12}{2(-3)}=\frac{-12}{-6}=2'), 'Two negatives divide to a positive.'),
     (m('f(2)=-3(4)+12(2)-5=-12+24-5=7') + '. a = −3 < 0, so it opens down: 7 is the MAXIMUM.', '"Minimum 7" forgot that a negative a opens down. x = −2 lost a minus sign (and f(−2) = −41). x = 0 with −5 is just the y-intercept. −17 forgot the 12x term.')],
    K_PAR, E_PAR))

# ---------- 40. Parabola from intercepts: minimum value ----------
a40 = -16 / ((0 + 4) * (0 - 2)); ok(a40, 2)
p40 = lambda x: a40 * (x + 4) * (x - 2)
ok(p40(-4), 0); ok(p40(2), 0); ok(p40(0), -16); ok((-4 + 2) / 2, -1); ok(p40(-1), -18)
ok(min(p40(i / 1000) for i in range(-6000, 4000)), -18)
ok(1 * (-1 + 4) * (-1 - 2), -9)                  # forgot a = 2
ok(p40(1), -10)                                    # axis sign slip, x = 1
ok(-a40 * (-1 + 4) * (-1 - 2), 18)                 # solved a with the wrong sign
tw = lambda x: 2 * (x + 1) * (x - 3); ok(tw(0), -6); ok(tw(1), -8)
QS.append(mc(2, 'REP', 'Parabola from its x-intercepts',
    'A parabola has x-intercepts ' + m('-4') + ' and ' + m('2') + ' and passes through ' + m('(0,\\ -16)') + '. What is the minimum value of the function?',
    [m('-18'), m('-16'), m('-9'), m('-10'), m('18')],
    'Write y = a(x + 4)(x − 2) and use (0, −16) to find a. The vertex is halfway between the two intercepts.',
    'Two friends stand on the ground at x = −4 and x = 2 and throw a rope that sags between them. The lowest point of the rope is exactly in the middle of the two friends.',
    dict(type='graph', x=[-3, 5], y=[-10, 6], gx=1, gy=2, params=[dict(n='a', l='stretch a', min=0.5, max=3, s=0.5, v=1)],
         fns=[dict(f='p.a*(x+1)*(x-3)', c='--force')], pts=[dict(x=0, y=-6, l='(0, −6)', c='--ke'), dict(x=1, y='-4*p.a', l='bottom', c='--neg')],
         read="'a = '+nf(p.a,1)+': y-intercept '+nf(-3*p.a,2)+', lowest point (1, '+nf(-4*p.a,2)+').'+(abs(p.a-2)<1e-9?" + YES + "The curve goes through (0, −6)!</b>':' Change a until the curve hits the orange dot.')",
         tip='The intercepts stay at −1 and 3. Change a until the curve passes through (0, −6), then read the bottom point.'),
    'A parabola has x-intercepts ' + m('-1') + ' and ' + m('3') + ' and passes through ' + m('(0,\\ -6)') + '. Find its minimum value.',
    [('Use the intercepts.', m('y=a(x+1)(x-3)')),
     ('Plug in (0, −6) to find a.', m('-6=a(1)(-3)=-3a') + ', so ' + m('a=2')),
     ('The axis is halfway between −1 and 3.', m(r'x=\frac{-1+3}{2}=1')),
     ('Height at x = 1.', m('y=2(2)(-2)=-8'))],
    m('-8'),
    [(m('y=a(x+4)(x-2)') + ' and ' + m('-16=a(4)(-2)=-8a') + ', so ' + m('a=2') + '.', 'Plug the y-intercept into intercept form to find a.'),
     ('Axis ' + m(r'x=\frac{-4+2}{2}=-1') + '. ' + m('y=2(3)(-3)=-18') + '. a > 0 opens up, so −18 is the minimum.', '−16 is the y-intercept, not the lowest point. −9 forgot a = 2. −10 used the axis x = 1 (sign slip). 18 solved a = −2 by mistake.')],
    K_PAR, E_PAR))

# ---------- 41. Exponential from two points (numeric entry) ----------
b41 = (96 / 12) ** (1 / 3); ok(b41, 2); a41 = 12 / b41 ** 2; ok(a41, 3)
ok(a41 * b41 ** 2, 12); ok(a41 * b41 ** 5, 96); ok(a41 * b41 ** 4, 48)
ok(12 + 2 * (96 - 12) / 3, 68); ok(96 / 4, 24)       # slips named in the how step: straight line, divide by 4
b_t = (80 / 10) ** (1 / 3); ok(b_t, 2); ok(10 / b_t, 5); ok(5 * 2 ** 3, 40)
QS.append(ne(2, 'MOD', 'Exponential model from two points',
    'An exponential function ' + m('y=ab^x') + ' passes through ' + m('(2,\\ 12)') + ' and ' + m('(5,\\ 96)') + '. What is the value of y when ' + m('x=4') + '? Enter a whole number.',
    48, 0.001, '48',
    'Divide: ab⁵ ÷ ab² = b³ = 96 ÷ 12 = 8. So b = 2. Then use (2, 12) to find a.',
    'A pile of rice that doubles on every square of a chessboard. If you know how much is on square 2 and on square 5, you can work out how much it multiplies by each square, and then fill in square 4.',
    dict(type='grow', start=5, mult=2, nmax=5, n0=1, unit='y', word='steps of x', tip='This is the twin: start 5, times 2 each step. Slide to 3 steps and read y.'),
    'An exponential ' + m('y=ab^x') + ' passes through ' + m('(1,\\ 10)') + ' and ' + m('(4,\\ 80)') + '. Find y when ' + m('x=3') + '.',
    [('One equation per point.', m('ab=10') + ' and ' + m('ab^4=80')),
     ('Divide. The a cancels.', m(r'b^3=\frac{80}{10}=8') + ', so ' + m('b=2')),
     ('Find a.', m('a\\cdot2=10') + ', so ' + m('a=5')),
     ('Plug in x = 3.', m('y=5\\cdot2^3=40'))],
    m('y=40'),
    [(m(r'\frac{ab^5}{ab^2}=b^3=\frac{96}{12}=8') + ', so ' + m('b=2') + '. Then ' + m('a\\cdot2^2=12') + ', ' + m('a=3') + '.', 'From x = 2 to x = 5 is 3 steps, so you get b³.'),
     (m('y=3\\cdot2^4=3\\cdot16=48'), 'Faster: x = 4 is one step before x = 5, so divide 96 by b = 2: 48. A common slip is 24 (dividing by 4) or 68 (treating it as a straight line).')],
    K_EXP, E_EXP))

# ---------- 42. Inverse of a rational function ----------
f42 = lambda x: (3 * x - 2) / (x + 4)
inv = lambda x: (4 * x + 2) / (3 - x)
for x in [0, 1, 2.5, -1, 7, -3]: ok(inv(f42(x)), x); ok(f42(inv(x if x != 3 else 0.5)), x if x != 3 else 0.5)
w1 = lambda x: (x + 4) / (3 * x - 2); w2 = lambda x: (4 * x - 2) / (3 - x); w3 = lambda x: (4 * x + 2) / (x - 3); w4 = lambda x: (3 * x + 2) / (4 - x)
for w in (w1, w2, w3, w4): assert abs(w(f42(1)) - 1) > 0.05 or abs(w(f42(2)) - 2) > 0.05
ft = lambda x: (2 * x - 1) / (x + 3); it = lambda x: (3 * x + 1) / (2 - x)
for x in [0, 1, 4, -2]: ok(it(ft(x)), x)
QS.append(mc(2, 'FUN', 'Inverse of a rational function',
    'If ' + m(r'f(x)=\frac{3x-2}{x+4}') + ', what is ' + m('f^{-1}(x)') + '?',
    [m(r'\frac{4x+2}{3-x}'), m(r'\frac{x+4}{3x-2}'), m(r'\frac{4x-2}{3-x}'), m(r'\frac{4x+2}{x-3}'), m(r'\frac{3x+2}{4-x}')],
    'Write y = (3x − 2)/(x + 4). Swap x and y, multiply both sides by the bottom, then get every y term on one side and factor y out.',
    'f is a machine that turns an input into an output. The inverse is the machine run backwards: give it the output and it hands back the input. To build it, swap the roles of x and y and solve for y again.',
    dict(type='machine', x=[0, 5, 1, 1], rows=[dict(l='f', ops=[dict(l='(2x − 1)/(x + 3)', f='(2*x-1)/(x+3)')]), dict(l='then f⁻¹', frm=0, ops=[dict(l='(3x + 1)/(2 − x)', f='(3*x+1)/(2-x)')])],
         note='If the second row always gives back the number you started with, the inverse is right.',
         tip='Slide the input. The second machine always returns your starting number.'),
    'Find the inverse of ' + m(r'f(x)=\frac{2x-1}{x+3}') + '.',
    [('Write y and swap x and y.', m(r'x=\frac{2y-1}{y+3}')),
     ('Multiply by the bottom.', m('x(y+3)=2y-1') + ', so ' + m('xy+3x=2y-1')),
     ('y terms on one side, the rest on the other.', m('xy-2y=-3x-1')),
     ('Factor y out and divide.', m(r'y(x-2)=-3x-1') + ', so ' + m(r'y=\frac{-3x-1}{x-2}=\frac{3x+1}{2-x}'))],
    m(r'f^{-1}(x)=\frac{3x+1}{2-x}'),
    [('Swap: ' + m(r'x=\frac{3y-2}{y+4}') + '. Multiply: ' + m('xy+4x=3y-2') + '.', 'Clear the fraction before moving terms.'),
     (m('xy-3y=-4x-2') + ', ' + m('y(x-3)=-4x-2') + ', so ' + m(r'y=\frac{-4x-2}{x-3}=\frac{4x+2}{3-x}'), '(x + 4)/(3x − 2) is 1/f, not the inverse. (4x − 2)/(3 − x) lost a sign when moving −2. (4x + 2)/(x − 3) forgot that dividing by (x − 3) flips the sign. (3x + 2)/(4 − x) just swapped the numbers around. Check any choice: f(1) = 1/5 and f⁻¹(1/5) must be 1.')],
    K_FUN, E_FUN))

# ---------- 43. Odd function ----------
cands = [lambda x: 2 * x ** 3 - 5 * x, lambda x: x ** 4 + x ** 2, lambda x: x ** 3 + 1, lambda x: abs(x) + 2, lambda x: x ** 3 - x ** 2]
xs = [0.5, 1, 2, 3.7]
odd = [all(abs(f(-x) + f(x)) < 1e-9 for x in xs) for f in cands]
assert odd == [True, False, False, False, False], odd
ev = [all(abs(f(-x) - f(x)) < 1e-9 for x in xs) for f in cands]
assert ev == [False, True, False, True, False], ev
gt = lambda x: x ** 5 + 2 * x; assert all(abs(gt(-x) + gt(x)) < 1e-9 for x in xs)
QS.append(mc(2, 'FUN', 'Odd and even functions',
    'Which function is odd?',
    [m('f(x)=2x^3-5x'), m('f(x)=x^4+x^2'), m('f(x)=x^3+1'), m('f(x)=|x|+2'), m('f(x)=x^3-x^2')],
    'Odd means f(−x) = −f(x) for every x. Put −x in and see if every term just changes sign.',
    'An odd function is like a pinwheel: spin its graph half a turn around the origin and it lands on itself. An even function is like a butterfly: fold it along the y-axis and the two wings match.',
    dict(type='graph', x=[-2.5, 2.5], y=[-6, 6], gx=0.5, gy=1, fns=[dict(f='x**5/8+2*x', c='--force')], trace=dict(v=1, l='move x', s=0.01),
         read="'f('+nf(x,2)+') = '+nf(v[0],3)+' and f('+nf(-x,2)+') = '+nf((-x)**5/8+2*(-x),3)+(abs(x)>0.01?" + YES + "same size, opposite sign</b>':'')",
         tip='Slide x. The value at −x is always the opposite of the value at x: that is odd.'),
    'Is ' + m('g(x)=x^5+2x') + ' odd, even or neither?',
    [('Replace every x with −x.', m('g(-x)=(-x)^5+2(-x)')),
     ('An odd power keeps the minus sign.', m('g(-x)=-x^5-2x')),
     ('Factor out the minus.', m('g(-x)=-(x^5+2x)=-g(x)')),
     ('That is the rule for odd.', 'odd')],
    'odd',
    [(m('f(-x)=2(-x)^3-5(-x)=-2x^3+5x=-(2x^3-5x)=-f(x)') + '. Odd.', 'Only odd powers of x and no constant: every term flips sign.'),
     ('Check the others at x = 1 and x = −1.', 'x⁴ + x² is even (same value at 1 and −1). x³ + 1: f(1) = 2 but f(−1) = 0, neither. |x| + 2 is even. x³ − x²: f(1) = 0 but f(−1) = −2, neither. A constant like + 1 or an even power like x² breaks oddness.')],
    'Odd: ' + m('f(-x)=-f(x)') + ' (spins onto itself around the origin). Even: ' + m('f(-x)=f(x)') + ' (mirror over the y-axis). Polynomials: only odd powers and no constant means odd.',
    'Plug in 1 and −1. Odd gives opposite answers. Even gives the same answer.'))

# ---------- 44. Rational inequality ----------
true44 = lambda x: (x - 3) / (x + 1) >= 0
opts44 = [lambda x: x < -1 or x >= 3, lambda x: x <= -1 or x >= 3, lambda x: -1 < x <= 3, lambda x: x >= 3, lambda x: x > -1]
pts44 = [i / 4 for i in range(-40, 41) if i != -4]
assert all(opts44[0](x) == true44(x) for x in pts44)
for o in opts44[2:]: assert any(o(x) != true44(x) for x in pts44)
assert opts44[1](-1)  # includes x = -1, where the fraction is undefined
tw44 = lambda x: (x - 1) / (x + 2) <= 0
assert all(tw44(x) == (-2 < x <= 1) for x in [i / 4 for i in range(-40, 41) if i != -8])
QS.append(mc(2, 'ALG', 'Rational inequality',
    'Which is the solution of ' + m(r'\frac{x-3}{x+1}\ge0') + '?',
    [m('x<-1') + ' or ' + m(r'x\ge3'), m(r'x\le-1') + ' or ' + m(r'x\ge3'), m(r'-1<x\le3'), m(r'x\ge3') + ' only', m('x>-1')],
    'The sign can only change at x = 3 (top is 0) and x = −1 (bottom is 0). Test one number in each piece. The bottom can never be 0.',
    'A fraction is positive when the top and the bottom are on the same team: both positive or both negative. Mark the two "switch points" on a number line, then test one number in each zone.',
    dict(type='graph', x=[-5, 4], y=[-6, 6], gx=1, gy=1, fns=[dict(f='(x-1)/(x+2)', c='--force')], vl=[dict(x=-2, l='x = −2: not allowed')], shade=dict(f='(x-1)/(x+2)<=0', c='--pos'), trace=dict(v=0, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': (x − 1)/(x + 2) = '+nf(v[0],3)+(v[0]<=0?" + YES + "≤ 0, it works</b>':' > 0, it does not work')",
         tip='The green part of the x-axis is where the fraction is 0 or negative. It starts just after −2 (open) and ends at 1 (closed).'),
    'Solve ' + m(r'\frac{x-1}{x+2}\le0') + '.',
    [('Switch points: top = 0 at x = 1, bottom = 0 at x = −2.', m('x=1,\\ x=-2')),
     ('Test x = −3: (−4)/(−1) = 4, positive. No.', ''),
     ('Test x = 0: (−1)/(2) = −0.5, negative. Yes.', ''),
     ('Test x = 2: (1)/(4), positive. No. Include x = 1 (it gives 0), never include x = −2.', m(r'-2<x\le1'))],
    m(r'-2<x\le1'),
    [('Switch points 3 and −1. Test −2: (−5)/(−1) = 5 ✓. Test 0: (−3)/(1) = −3 ✗. Test 4: (1)/(5) ✓.', 'The fraction is positive outside the switch points.'),
     ('Include x = 3 (the fraction is 0) but never x = −1 (dividing by 0): ' + m('x<-1') + ' or ' + m(r'x\ge3'), 'x ≤ −1 lets in a 0 on the bottom. −1 < x ≤ 3 is where the fraction is NEGATIVE. "x ≥ 3 only" forgot the left piece where both top and bottom are negative. x > −1 just solved the bottom.')],
    'Rational inequality: mark where the top is 0 and where the bottom is 0, test one number in each zone. Top zeros can be included with ≥ or ≤. Bottom zeros are NEVER included.',
    'Same signs on top and bottom give a positive fraction. Bottom = 0 always gets an open circle.'))

# ---------- 45. Exponential equation with a common base ----------
ok(2 * (5 + 1), 3 * (5 - 1)); ok(4 ** 6, 8 ** 4)
for w, why in [(2, 'forgot to distribute'), (-5, 'swapped 2 and 3'), (3, 'used 8 = 4 squared'), (-1, 'distributed -3 as +3')]:
    assert 4 ** (w + 1) != 8 ** (w - 1), w
ok(2 * 2 + 1, 3 * 2 - 1); ok(3 * (-5 + 1), 2 * (-5 - 1)); ok(3 + 1, 2 * (3 - 1)); ok(2 * (-1 + 1), 3 * (-1) + 3)
ok(2 * (4 - 1), 3 * (4 - 2)); ok(9 ** 3, 27 ** 2)
QS.append(mc(2, 'ALG', 'Exponential equation: same base',
    'Solve ' + m('4^{x+1}=8^{x-1}') + '.',
    [m('x=5'), m('x=2'), m('x=-5'), m('x=3'), m('x=-1')],
    '4 = 2² and 8 = 2³. Rewrite both sides as powers of 2, then set the exponents equal.',
    'Two people describe the same amount in different money: one in quarters, one in dollars. To compare, change both into cents. Here, change both 4 and 8 into powers of 2.',
    dict(type='graph', x=[0, 7], y=[-2, 16], gx=1, gy=2, fns=[dict(f='2*(x-1)', c='--force', l='left: 2(x − 1)', lx=6), dict(f='3*(x-2)', c='--ke', l='right: 3(x − 2)', lx=1.4)], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': 9 to the x − 1 is 3 to the '+nf(v[0],2)+', 27 to the x − 2 is 3 to the '+nf(v[1],2)+(abs(v[0]-v[1])<0.03?" + YES + "same power of 3, so equal</b>':'')",
         tip='These lines are the powers of 3 on each side. The two sides are equal where the lines meet.'),
    'Solve ' + m('9^{x-1}=27^{x-2}') + '.',
    [('Write both bases as powers of 3.', m('9=3^2,\\ 27=3^3')),
     ('Power of a power: multiply.', m('3^{2(x-1)}=3^{3(x-2)}')),
     ('Same base, so the exponents are equal.', m('2x-2=3x-6')),
     ('Solve.', m('x=4'))],
    m('x=4'),
    [(m('(2^2)^{x+1}=(2^3)^{x-1}') + ', so ' + m('2(x+1)=3(x-1)'), 'Multiply the outside power by the WHOLE inside.'),
     (m('2x+2=3x-3') + ', so ' + m('x=5') + '. Check: ' + m('4^6=4096=8^4') + '.', 'x = 2 forgot to distribute (2x + 1 = 3x − 1). x = −5 swapped the 2 and the 3. x = 3 wrote 8 as 4² (it is not: 4² = 16). x = −1 turned −3 into +3.')],
    'Same base rule: if ' + m('b^M=b^N') + ' then ' + m('M=N') + '. Rewrite 4, 8, 16, 32 as powers of 2 and 9, 27, 81 as powers of 3. Power of a power: ' + m('(b^m)^n=b^{mn}') + '.',
    'Change both sides to the same base, then just compare the exponents.'))

# ---------- 46. Double angle from tan in Quadrant II ----------
th = pi - atan(3 / 4)
ok(tan(th), -0.75); assert pi / 2 < th < pi
ok(sin(th), 0.6); ok(cos(th), -0.8)
ok(cos(2 * th), 7 / 25); ok(0.8 ** 2 - 0.6 ** 2, 7 / 25)
ok(sin(2 * th), -24 / 25); ok(-sin(2 * th), 24 / 25); ok(sin(th) ** 2 - cos(th) ** 2, -7 / 25); ok((0.8 - 0.6) ** 2, 1 / 25)
tt = pi - asin(5 / 13); ok(cos(2 * tt), 119 / 169); ok(1 - 2 * (5 / 13) ** 2, 119 / 169)
QS.append(mc(2, 'TRIG', 'Double angle from a triangle',
    'If ' + m(r'\tan\theta=-\frac34') + ' and ' + m(r'\theta') + ' is in Quadrant II, what is ' + m(r'\cos2\theta') + '?',
    [m(r'\frac{7}{25}'), m(r'-\frac{7}{25}'), m(r'\frac{24}{25}'), m(r'-\frac{24}{25}'), m(r'\frac{1}{25}')],
    'Draw a 3-4-5 triangle. In Quadrant II, sin is positive and cos is negative. Then use cos 2θ = cos²θ − sin²θ.',
    'tan = −3/4 is a ramp that rises 3 for every 4 you walk, pointing up and to the LEFT (Quadrant II). The slanted side of that 3-4-5 triangle is 5, so you can read sin and cos straight off it.',
    dict(type='circle', deg=157, tan=True, double=True, tip='This is the twin angle, about 157° in Quadrant II. Compare cos²θ − sin²θ with cos 2θ: always the same.'),
    'If ' + m(r'\sin\theta=\frac{5}{13}') + ' and ' + m(r'\theta') + ' is in Quadrant II, find ' + m(r'\cos2\theta') + '.',
    [('You only know sin, so use the sin version of the double angle.', m(r'\cos2\theta=1-2\sin^2\theta')),
     ('Square sin.', m(r'\sin^2\theta=\frac{25}{169}')),
     ('Double it.', m(r'2\cdot\frac{25}{169}=\frac{50}{169}')),
     ('Subtract from 1.', m(r'\cos2\theta=1-\frac{50}{169}=\frac{119}{169}'))],
    m(r'\frac{119}{169}'),
    [('3-4-5 triangle. Quadrant II: ' + m(r'\sin\theta=\frac35') + ', ' + m(r'\cos\theta=-\frac45') + '.', 'tan = sin ÷ cos = (3/5) ÷ (−4/5) = −3/4. ✓'),
     (m(r'\cos2\theta=\cos^2\theta-\sin^2\theta=\frac{16}{25}-\frac{9}{25}=\frac{7}{25}'), '−7/25 did sin² − cos² (backwards). −24/25 is sin 2θ, the wrong formula. 24/25 is sin 2θ with the sign lost. 1/25 squared (cos − sin) instead.')],
    'Double angle: ' + m(r'\sin2\theta=2\sin\theta\cos\theta') + ', ' + m(r'\cos2\theta=\cos^2\theta-\sin^2\theta=1-2\sin^2\theta=2\cos^2\theta-1') + '. Find sin and cos from a right triangle, then fix the signs by the quadrant.',
    'Draw the triangle, write sin and cos with the right signs, then plug in. Squares make the signs disappear in cos 2θ.'))

# ---------- 47. Polynomial: crossing, touching, end behavior ----------
f47 = lambda x: -x * (x - 2) ** 2 * (x + 3)
sg = lambda v: (v > 0) - (v < 0)
assert sg(f47(-3.01)) != sg(f47(-2.99))            # crosses at -3
assert sg(f47(-0.01)) != sg(f47(0.01))             # crosses at 0
assert sg(f47(1.99)) == sg(f47(2.01)) == -1        # touches at 2
assert f47(1000) < 0 and f47(-1000) < 0            # both ends down
for x in (3, -2): assert f47(x) != 0               # sign-slip roots are not roots
t47 = lambda x: x * (x + 1) ** 2 * (x - 3)
assert sg(t47(-1.01)) == sg(t47(-0.99)) and t47(1000) > 0 and t47(-1000) > 0
QS.append(mc(2, 'REP', 'Polynomial graph: zeros and end behavior',
    'Which describes the graph of ' + m('f(x)=-x(x-2)^2(x+3)') + '?',
    ['crosses the x-axis at ' + m('x=-3') + ' and ' + m('x=0') + ', touches at ' + m('x=2') + ', both ends go down',
     'crosses the x-axis at ' + m('x=2') + ', touches at ' + m('x=-3') + ' and ' + m('x=0') + ', both ends go down',
     'crosses the x-axis at ' + m('x=-3') + ' and ' + m('x=0') + ', touches at ' + m('x=2') + ', both ends go up',
     'crosses the x-axis at ' + m('x=-3') + ' and ' + m('x=0') + ', touches at ' + m('x=2') + ', left end up and right end down',
     'crosses the x-axis at ' + m('x=3') + ' and ' + m('x=0') + ', touches at ' + m('x=-2') + ', both ends go down'],
    'A squared factor makes the graph touch and bounce. A single factor makes it cross. Multiply the leading parts: −x · x² · x = −x⁴.',
    'The x-axis is a road. At most zeros the graph drives straight across the road. At a squared zero it only taps the road and turns back, like a ball bouncing.',
    dict(type='graph', x=[-2, 4], y=[-20, 20], gx=1, gy=5, fns=[dict(f='x*(x+1)**2*(x-3)', c='--force')], pts=[dict(x=-1, y=0, l='bounce', c='--ke'), dict(x=0, y=0, l='cross', c='--pos'), dict(x=3, y=0, l='cross', c='--pos')], trace=dict(v=1, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': f(x) = '+nf(v[0],3)",
         tip='This is the twin g(x) = x(x + 1)²(x − 3). Slide x past −1: the graph touches 0 and bounces back. Past 0 and 3 it crosses.'),
    'Describe the graph of ' + m('g(x)=x(x+1)^2(x-3)') + '.',
    [('Zeros come from each factor.', m('x=0,\\ x=-1,\\ x=3')),
     ('(x + 1) is squared: touch and bounce at −1.', ''),
     ('x and (x − 3) appear once: cross at 0 and 3.', ''),
     ('Leading term: x · x² · x = x⁴. Even power, positive: both ends go up.', 'both ends up')],
    'crosses at 0 and 3, touches at −1, both ends up',
    [('Zeros: ' + m('x=0') + ' (once, cross), ' + m('x=2') + ' (squared, touch), ' + m('x=-3') + ' (once, cross).', 'Set each factor to 0. (x + 3) = 0 gives −3, not 3.'),
     ('Leading term ' + m('-x\\cdot x^2\\cdot x=-x^4') + ': even power with a minus, so both ends go DOWN.', 'Swapping cross and touch mixes up which factor is squared. "Both ends up" forgot the minus. "Left up, right down" treated it like an odd power. 3 and −2 flipped the signs of the zeros.')],
    K_END + ' A factor to an even power (like ' + m('(x-2)^2') + ') touches the x-axis. A factor to an odd power crosses.',
    'Squared factor: bounce. Single factor: cross. Then look only at the biggest power for the ends.'))

# ---------- 48. Composition and inverse from tables ----------
F = {1: 3, 2: 5, 3: 4, 4: 1, 5: 2}; G = {1: 5, 2: 4, 3: 1, 4: 3, 5: 2}
Ginv = {v: k for k, v in G.items()}; Finv = {v: k for k, v in F.items()}
assert len(Ginv) == 5 and len(Finv) == 5
ans48 = F[G[4]] - Ginv[5]; ok(ans48, 3)
ok(G[F[4]] - Ginv[5], 4)            # composed in the wrong order
ok(F[G[4]] - G[5], 2)                 # used g(5) instead of g inverse of 5
ok(Finv[G[4]] - Ginv[5], 0)           # read the f table backwards
ok(F[G[4]] - 1 / G[5], 3.5)           # treated g^-1 as 1/g
assert len({3, 4, 2, 0, 3.5}) == 5
F2 = {1: 2, 2: 4, 3: 1, 4: 5, 5: 3}; G2 = {1: 3, 2: 5, 3: 4, 4: 2, 5: 1}
F2inv = {v: k for k, v in F2.items()}; ok(F2[G2[2]] - F2inv[4], 1)
QS.append(mc(2, 'FUN', 'Composition and inverse from a table',
    'Use the table. What is ' + m(r'f\big(g(4)\big)-g^{-1}(5)') + '?' + tbl([('x', [1, 2, 3, 4, 5]), (m('f(x)'), [F[i] for i in range(1, 6)]), (m('g(x)'), [G[i] for i in range(1, 6)])]),
    ['3', '4', '2', '0', '3.5'],
    'f(g(4)): find g(4) in the g row, then look that number up in the f row. g⁻¹(5): find 5 in the g ROW and read the x above it.',
    'The table is two vending machines. Type a number in the top row and machine g drops out the number below it. For the inverse, you go the other way: you see what came out and ask which button was pressed.',
    dict(type='machine', x=[1, 5, 1, 2], rows=[dict(l='g then f', ops=[dict(l='g', f='[0,3,5,4,2,1][x]'), dict(l='f', f='[0,2,4,1,5,3][x]')])],
         note='Twin tables: f(1..5) = 2, 4, 1, 5, 3 and g(1..5) = 3, 5, 4, 2, 1.',
         tip='Slide the input to 2: g gives 5, then f of 5 gives 3.'),
    'Twin tables: f(1..5) = 2, 4, 1, 5, 3 and g(1..5) = 3, 5, 4, 2, 1. Find ' + m(r'f\big(g(2)\big)-f^{-1}(4)') + '.',
    [('Inside first: g(2).', m('g(2)=5')),
     ('Then f of that.', m('f(5)=3')),
     ('f⁻¹(4): find 4 in the f row. It sits under x = 2.', m('f^{-1}(4)=2')),
     ('Subtract.', m('3-2=1'))],
    '1',
    [(m('g(4)=3') + ', then ' + m('f(3)=4') + '.', 'Always do the inside function first.'),
     ('5 is in the g row under x = 1, so ' + m('g^{-1}(5)=1') + '. Answer: ' + m('4-1=3'), '4 did g(f(4)), the wrong order. 2 used g(5) = 2 instead of g⁻¹(5). 0 read the f row backwards (f⁻¹(3) instead of f(3)). 3.5 treated g⁻¹ as 1 ÷ g.')],
    K_FUN + ' From a table: ' + m('g^{-1}(5)') + ' means find 5 in the g row and read the x above it.',
    'Inside first. For an inverse, read the table from the bottom up.'))

assert len(QS) == 11
for q in QS:
    assert q['sec'] == 2 and not q['calc']
    for s in [q['q'], q['h'], q['kid'], q['key'], q['easy'], str(q.get('opts', ''))]:
        assert '\u2014' not in s
print('real_qs_d ok', len(QS))
