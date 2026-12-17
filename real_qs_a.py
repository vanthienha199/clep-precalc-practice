from real_common import *
"""Real-style CLEP exam, Section 1 (calculator allowed), questions 1 to 12.
Every correct answer and every wrong choice is checked with numeric asserts."""

QS = []
S1 = 1


def tbl(rows):
    """Small HTML table: rows = [(label, [values...]), ...]."""
    h = '<table style="border-collapse:collapse;margin:8px 0;font-size:15px">'
    for i, (lab, vals) in enumerate(rows):
        tag = 'th' if i == 0 else 'td'
        h += '<tr><th style="border:1px solid var(--line);padding:4px 10px;background:var(--soft)">' + lab + '</th>'
        h += ''.join('<' + tag + ' style="border:1px solid var(--line);padding:4px 12px;text-align:center">' + str(v) + '</' + tag + '>' for v in vals) + '</tr>'
    return h + '</table>'


# ---------- 1. Exponential model from two points: predict ----------
b1 = 1.6 ** 0.25; a1 = 1500 / b1 ** 2
ok(a1 * b1 ** 2, 1500); ok(a1 * b1 ** 6, 2400); ok(a1 * b1 ** 10, 3840)
ok(2400 + (2400 - 1500) / 4 * 4, 3300)                  # linear: add 225 per year
ok(round(1500 * b1 ** 10), 4857)                        # used 1500 as the start value a
ok(round(2400 * 1.15 ** 4), 4198)                       # 60% over 4 years read as 15% per year
ok(2400 * 1.6 ** 2, 6144)                               # counted t = 6 to 10 as two 4-year steps
ok(800 / 1.25, 640); ok(640 * 1.25 ** 3, 1250); ok(1250 * 1.5625, 1953.125)
QS.append(mc(S1, 'MOD', 'Exponential model from two points',
    'A town\'s population follows ' + m('P=ab^t') + ', where t is years after 2020. In year ' + m('t=2') + ' the population is 1,500, and in year ' + m('t=6') + ' it is 2,400. Based on this model, what will the population be in year ' + m('t=10') + '?',
    ['3,840', '3,300', '4,857', '4,198', '6,144'],
    'From t = 2 to t = 6 the population was multiplied by 2400 ÷ 1500 = 1.6. From t = 6 to t = 10 is another 4 years, so it multiplies by 1.6 again.',
    'Think of a savings jar that grows by the same PERCENT every year. If it grew by a factor of 1.6 in 4 years, then the next 4 years it grows by a factor of 1.6 again. Exponential means "same multiplier for the same length of time".',
    dict(type='graph', x=[0, 6], y=[0, 2500], gx=1, gy=250,
         params=[dict(n='a', l='start a', min=100, max=1000, s=20, v=400), dict(n='b', l='multiplier b', min=1, max=2, s=0.05, v=1.5)],
         fns=[dict(f='p.a*p.b**x', c='--force')], pts=[dict(x=1, y=800, l='(1, 800)', c='--ke'), dict(x=3, y=1250, l='(3, 1250)', c='--ke')],
         read="'At t = 1: '+nf(p.a*p.b,1)+'. At t = 3: '+nf(p.a*p.b**3,1)+'. At t = 5: '+nf(p.a*p.b**5,1)+'.'+(abs(p.a*p.b-800)<0.5&&abs(p.a*p.b**3-1250)<0.5?" + YES + "Both dots are on the curve!</b>':' Move the sliders until the curve goes through both dots.')",
         tip='Find a and b so the curve passes through both orange dots. Then read the value at t = 5.'),
    'A model ' + m('P=ab^t') + ' gives 800 at ' + m('t=1') + ' and 1,250 at ' + m('t=3') + '. What is P at ' + m('t=5') + '?',
    [('Write one equation for each point.', m('ab=800') + ' and ' + m('ab^3=1250')),
     ('Divide. The a cancels.', m(r'b^2=\frac{1250}{800}=1.5625')),
     ('From t = 3 to t = 5 is also 2 years, so multiply by the same 1.5625.', m(r'P(5)=1250\times1.5625')),
     ('Work it out.', m(r'P(5)=1953.125\approx1953'))],
    m(r'P(5)\approx1953'),
    [(m(r'\frac{ab^6}{ab^2}=b^4=\frac{2400}{1500}=1.6'), 'Dividing the two equations cancels a. 4 years of growth multiply by 1.6.'),
     ('t = 6 to t = 10 is 4 more years: ' + m(r'P(10)=2400\times1.6=3840'), 'Same length of time, same multiplier. No need to find a or b separately.'),
     ('So the answer is 3,840.', '3,300 adds 225 people each year: that is a LINE, not exponential. 4,857 used 1,500 as the start a, but a is the value at t = 0, not t = 2. 4,198 split the 60% growth into 15% per year, but percents multiply, they do not divide evenly. 6,144 multiplied by 1.6 twice, but t = 6 to t = 10 is only one 4-year step.')],
    K_EXP, E_EXP, calc=True))

# ---------- 2. Exponential decay from two points: find the start ----------
b2 = 0.25 ** 0.25; a2 = 200 / b2
ok(a2 * b2, 200); ok(a2 * b2 ** 5, 50); r1(a2, 282.8)
ok(200 / 0.5, 400)                                      # thought it halves every hour
ok(200 + (200 - 50) / 4, 237.5)                          # linear: 37.5 mg per hour
r1(200 / 0.25 ** 0.2, 263.9)                             # counted 5 steps instead of 4
assert abs(a2 - 200) > 1                                 # 200 is the value at t = 1, not t = 0
ok(324 * (2 / 3) ** 4, 64); ok(324 / (2 / 3), 486)
QS.append(mc(S1, 'MOD', 'Exponential decay from two points',
    'The amount of a medicine in the blood follows ' + m('A=ab^t') + ', with t in hours after the dose. One hour after the dose there are 200 mg, and five hours after the dose there are 50 mg. About how many mg were given at ' + m('t=0') + '?',
    [m(r'\approx282.8') + ' mg', '400 mg', '237.5 mg', m(r'\approx263.9') + ' mg', '200 mg'],
    'Divide: b⁴ = 50 ÷ 200 = 0.25, so b = 0.25^(1/4). Then a · b = 200, so a = 200 ÷ b.',
    'Your body cleans out the same FRACTION of the medicine every hour, like a cookie jar where you always eat the same part of what is left. To find how much was there at the start, you go one hour BACK, so you divide by the hourly fraction.',
    dict(type='grow', start=486, mult=2 / 3, ml='(2/3)', nmax=6, unit='mg', word='hours', d=1,
         tip='This is the example: 486 mg at the start, and 2/3 of it stays every hour. Slide to 1 hour and to 5 hours and check 324 and 64.'),
    'A medicine follows ' + m('A=ab^t') + '. At ' + m('t=1') + ' there are 324 mg, and at ' + m('t=5') + ' there are 64 mg. How much was given at ' + m('t=0') + '?',
    [('One equation for each point.', m('ab=324') + ' and ' + m('ab^5=64')),
     ('Divide. The a cancels. From t = 1 to t = 5 is 4 hours.', m(r'b^4=\frac{64}{324}')),
     ('Take the 4th root.', m(r'b=\left(\frac{64}{324}\right)^{1/4}=\frac23')),
     ('Go back one hour from t = 1: divide by b.', m(r'a=\frac{324}{2/3}=486') + ' mg')],
    '486 mg',
    [(m(r'b^4=\frac{50}{200}=0.25') + ', so ' + m(r'b=0.25^{1/4}\approx0.7071'), 'Four hours pass between t = 1 and t = 5, so the multiplier shows up 4 times.'),
     (m(r'a=\frac{200}{0.7071}\approx282.8') + ' mg', 'At t = 1 the amount is a · b, so divide by b to go back to t = 0.'),
     ('So about 282.8 mg.', '400 mg assumes it halves every hour, but it only drops to 1/4 over FOUR hours. 237.5 mg treats the drop as a straight line (37.5 mg each hour). 263.9 mg took the 5th root, but there are only 4 steps from t = 1 to t = 5. 200 mg is the amount at t = 1, not at t = 0.')],
    K_EXP, E_EXP, calc=True))

# ---------- 3. Graph and intersect: ln x = 3 - x (numeric entry) ----------
x3 = bis(lambda x: log(x) - 3 + x, 1, 3); r2(x3, 2.21)
assert abs(log(3) - 0) > 1 and abs(log(2.21) - (3 - 2.21)) < 0.01
x3w = bis(lambda x: log(x) - 4 + x, 1, 4); r2(x3w, 2.93)
QS.append(ne(S1, 'REP', 'Calculator: graph and intersect',
    'Use the graphing calculator. Solve ' + m(r'\ln x=3-x') + '. Enter your answer rounded to 2 decimal places.',
    x3, 0.01, '2.21',
    'Graph Y1 = ln(X) and Y2 = 3 − X. Find where they cross. On Desmos, tap the crossing point to see its coordinates.',
    'One graph climbs slowly (ln x), the other slides down at a steady pace (3 − x). They can only meet once. The x where they meet makes both sides equal.',
    dict(type='graph', x=[0.1, 5], y=[-2, 4], gx=1, gy=1,
         fns=[dict(f='log(x)', c='--force', l='ln x', lx=4.5), dict(f='4-x', c='--ke', l='4 − x', lx=0.9)], trace=dict(v=1, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': ln x = '+nf(v[0],3)+', 4 − x = '+nf(v[1],3)+(abs(v[0]-v[1])<0.02?" + YES + "they meet here</b>':'')",
         tip='Slide x until the two dots touch. That x is the answer of the example.'),
    'Solve ' + m(r'\ln x=4-x') + ' with the calculator. Round to 2 decimal places.',
    [('Put each side in its own graph.', 'Y1 = ' + m(r'\ln x') + ', Y2 = ' + m('4-x')),
     ('Graph both. There is one crossing point.', ''),
     ('Find the intersection (2nd TRACE, intersect, or tap the point in Desmos).', m(r'(2.93,\ 1.07)')),
     ('The answer is the x of the crossing point.', m(r'x\approx2.93'))],
    m(r'x\approx2.93'),
    [('Y1 = ' + m(r'\ln x') + ', Y2 = ' + m('3-x') + '. They cross at about ' + m(r'(2.21,\ 0.79)'), 'Check: ln 2.21 ≈ 0.79 and 3 − 2.21 = 0.79. Both sides match.'),
     ('Type 2.21.', 'Common slips: typing 0.79 (that is the y of the crossing, not x), or using log base 10 instead of ln (that gives about 2.59). On Desmos, ln is "ln", not "log".')],
    K_INT, E_INT, calc=True))

# ---------- 4. Largest real zero of a cubic ----------
c4 = lambda x: x ** 3 - 4 * x + 2
z1 = bis(c4, 1.2, 3); z2 = bis(c4, 0, 1); z3 = bis(c4, -3, -1)
r2(z1, 1.68); r2(z2, 0.54); r2(z3, -2.21)
c4b = lambda x: x ** 3 - 4 * x - 2
r2(bis(c4b, 1.5, 3), 2.21)                              # sign slip: solved x^3 - 4x - 2 = 0
r2(sqrt(4 / 3), 1.15)                                   # turning point, not a zero
w4 = lambda x: x ** 3 - 5 * x + 1; r2(bis(w4, 1, 3), 2.13)
QS.append(mc(S1, 'REP', 'Calculator: zeros of a polynomial',
    'Use the graphing calculator. What is the LARGEST real solution of ' + m('x^3-4x+2=0') + '?',
    [m(r'x\approx1.68'), m(r'x\approx0.54'), m(r'x\approx-2.21'), m(r'x\approx2.21'), m(r'x\approx1.15')],
    'Graph Y1 = X³ − 4X + 2. It crosses the x-axis 3 times. Find the zero farthest to the RIGHT.',
    'A roller coaster track crosses ground level three times. "Largest" means the crossing farthest to the right, not the highest point of the hill.',
    dict(type='graph', x=[-3, 3], y=[-6, 8], gx=1, gy=2, fns=[dict(f='x**3-5*x+1', c='--force')], hl=[dict(y='0', l='', c='--muted')], trace=dict(v=0, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)+(abs(v[0])<0.06?" + YES + "a zero (crossing)</b>':'')+'<br>Number of crossings: '+R(0)",
         tip='This is the example x³ − 5x + 1. Find all three crossings, then pick the one farthest right.'),
    'Find the largest real zero of ' + m('x^3-5x+1') + '.',
    [('Graph Y1 = ' + m('x^3-5x+1') + '.', ''),
     ('It crosses the x-axis three times: near −2.3, near 0.2 and near 2.1.', ''),
     ('Use 2nd TRACE, zero (or tap the point in Desmos) at the right-most crossing.', ''),
     ('Read the x value.', m(r'x\approx2.13'))],
    m(r'x\approx2.13'),
    [('Graph ' + m('y=x^3-4x+2') + '. The zeros are about ' + m('-2.21,\\ 0.54,\\ 1.68') + '.', 'A cubic can cross the x-axis up to 3 times.'),
     ('The largest is ' + m(r'x\approx1.68'), '0.54 and −2.21 are the other two zeros. 2.21 is the largest zero of x³ − 4x − 2 (a sign slip on the + 2). 1.15 is where the graph turns (the bottom of the valley), not where it crosses 0.')],
    'A zero (solution) is where the graph crosses the x-axis, y = 0. Largest = farthest right.',
    'Graph it, count the crossings, then pick the one on the right.', calc=True))

# ---------- 5. Temperature model from high and low ----------
T5 = lambda t: 72 + 12 * cos(2 * pi * (t - 15) / 24)
ok(T5(15), 84); ok(T5(3), 60); ok(T5(19), 78)
r1(72 + 12 * cos(radians(2 * pi * 4 / 24)), 84.0)        # calculator in DEGREE mode
r1(72 + 12 * cos(2 * pi * 19 / 24), 75.1)                # forgot the shift to 3 pm
ok(72 + 12 * cos(2 * pi * 4 / 12), 66)                   # used period 12
r1(72 + 12 * sin(2 * pi * 19 / 24), 60.4)                # used sine with no shift
Tw = lambda t: 80 + 10 * cos(2 * pi * (t - 16) / 24); ok(Tw(20), 85)
QS.append(mc(S1, 'TRIG', 'Sine model: amplitude, period, max and min',
    'On a summer day the temperature follows a sine-type curve with a period of 24 hours. The high is 84°F at 3 pm and the low is 60°F at 3 am. Using a model ' + m(r'T(t)=D+A\cos\left(\frac{2\pi}{24}(t-15)\right)') + ', with t in hours after midnight, what is the temperature at 7 pm?',
    ['78°F', m(r'\approx84.0') + '°F', m(r'\approx75.1') + '°F', '66°F', m(r'\approx60.4') + '°F'],
    'Middle line D = (84 + 60) ÷ 2 = 72. Amplitude A = (84 − 60) ÷ 2 = 12. 7 pm is t = 19. Calculator in RADIAN mode.',
    'The temperature swings like a swing: up to the high, down to the low, then back. The middle line is halfway between, and the amplitude is how far it swings above or below the middle.',
    dict(type='graph', x=[0, 24], y=[60, 100], gx=2, gy=5, fns=[dict(f='80+10*cos(2*PI*(x-16)/24)', c='--force')], hl=[dict(y='80', l='middle 80', c='--ke')], trace=dict(v=16, l='hour t', s=0.25),
         read="'t = '+nf(x,2)+' h: T = '+nf(v[0],2)+'°F'+(abs(x-20)<0.01?" + YES + "8 pm</b>':'')",
         tip='The example: high 90°F at 4 pm (t = 16), low 70°F at 4 am. Slide to t = 20 (8 pm).'),
    'High 90°F at 4 pm, low 70°F at 4 am, period 24 h. What is the temperature at 8 pm?',
    [('Middle line: halfway between high and low.', m(r'D=\frac{90+70}{2}=80')),
     ('Amplitude: half the distance from low to high.', m(r'A=\frac{90-70}{2}=10')),
     ('cos starts at its max, so shift to the high at t = 16.', m(r'T(t)=80+10\cos\left(\frac{2\pi}{24}(t-16)\right)')),
     ('8 pm is t = 20, 4 hours after the high.', m(r'T(20)=80+10\cos\left(\frac{\pi}{3}\right)=80+5=85'))],
    '85°F',
    [(m(r'D=72') + ', ' + m(r'A=12') + ', so ' + m(r'T(t)=72+12\cos\left(\frac{2\pi}{24}(t-15)\right)'), 'Check: T(15) = 72 + 12 = 84 (the high) and T(3) = 72 − 12 = 60 (the low).'),
     (m(r'T(19)=72+12\cos\left(\frac{2\pi\cdot4}{24}\right)=72+12\cos\left(\frac{\pi}{3}\right)=72+6=78'), '7 pm is 4 hours after the high at 3 pm.'),
     ('So 78°F.', '84.0 is DEGREE mode (cos of 1.05 degrees is almost 1). 75.1 forgot to shift by 15 hours. 66 used a period of 12 hours. 60.4 used sine with no shift, so the high is at the wrong time.')],
    'Max and min give the model: middle line D = (max + min) ÷ 2, amplitude A = (max − min) ÷ 2, period ' + m(r'=\frac{2\pi}{B}') + '. A cos curve starts at its max.',
    'Middle = average of high and low. Amplitude = half the gap.', calc=True))

# ---------- 6. Tide: first time at a given height ----------
h6 = lambda t: 5 + 3 * sin(pi * t / 6)
t6 = 6 * asin(2 / 3) / pi; ok(h6(t6), 7); r2(t6, 1.39)
t6b = 6 * (pi - asin(2 / 3)) / pi; ok(h6(t6b), 7); r2(t6b, 4.61)
r2(6 * degrees(asin(2 / 3)) / pi, 79.85)               # degree mode
r2(6 * (2 / 3) / pi, 1.27)                              # forgot arcsin
r2(6 * asin(2 / 3), 4.38)                               # forgot to divide by pi
assert all(h6(i / 1000) < 7 for i in range(1, int(t6 * 1000)))
ok(4 + 2 * sin(pi * 1 / 6), 5)
QS.append(mc(S1, 'TRIG', 'Sine model: solve for the time',
    'The water level at a pier is ' + m(r'h(t)=5+3\sin\left(\frac{\pi t}{6}\right)') + ' feet, t hours after midnight. Use the calculator. What is the FIRST time after midnight that the water level is 7 feet?',
    [m(r't\approx1.39') + ' h', m(r't\approx4.61') + ' h', m(r't\approx79.85') + ' h', m(r't\approx1.27') + ' h', m(r't\approx4.38') + ' h'],
    'Set 5 + 3 sin(πt/6) = 7, so sin(πt/6) = 2/3. Use sin⁻¹ in RADIAN mode, then solve for t. Or graph Y1 = h(t), Y2 = 7 and intersect.',
    'The tide goes up and down like a wave around a middle level of 5 feet. You want the first moment the water reaches the 7-foot mark on the post.',
    dict(type='graph', x=[0, 12], y=[0, 8], gx=1, gy=1, fns=[dict(f='4+2*sin(PI*x/6)', c='--force')], hl=[dict(y='5', l='y = 5', c='--neg')], trace=dict(v=0, l='hour t', s=0.01),
         read="'t = '+nf(x,2)+' h: level = '+nf(v[0],3)+' ft'+(abs(v[0]-5)<0.01?" + YES + "level is 5 ft</b>':'')",
         tip='The example: h = 4 + 2 sin(πt/6). Slide t from 0 and stop the FIRST time the curve meets the red line.'),
    'The level is ' + m(r'h(t)=4+2\sin\left(\frac{\pi t}{6}\right)') + ' ft. When is it first 5 ft?',
    [('Set it equal to 5.', m(r'4+2\sin\left(\frac{\pi t}{6}\right)=5')),
     ('Subtract 4, divide by 2.', m(r'\sin\left(\frac{\pi t}{6}\right)=\frac12')),
     ('The first angle with sine 1/2 is π/6.', m(r'\frac{\pi t}{6}=\frac{\pi}{6}')),
     ('Solve for t.', m('t=1') + ' h')],
    m('t=1') + ' h',
    [(m(r'3\sin\left(\frac{\pi t}{6}\right)=2') + ', so ' + m(r'\sin\left(\frac{\pi t}{6}\right)=\frac23'), 'Undo the + 5 first, then the × 3.'),
     (m(r'\frac{\pi t}{6}=\sin^{-1}\left(\frac23\right)\approx0.7297') + ', so ' + m(r't=\frac{6(0.7297)}{\pi}\approx1.39') + ' h', 'RADIAN mode. Multiply by 6, divide by π.'),
     ('So about 1.39 hours.', '4.61 is the SECOND time the level is 7 ft (on the way back down). 79.85 used DEGREE mode. 1.27 forgot sin⁻¹ and set πt/6 = 2/3. 4.38 forgot to divide by π.')],
    'To solve ' + m(r'D+A\sin(Bt)=y') + ': isolate the sine, use ' + m(r'\sin^{-1}') + ' in RADIAN mode, then divide by B. The first answer is the sin⁻¹ value; the second is π minus it.',
    'Or skip the algebra: graph both sides and find the first crossing.', calc=True))

# ---------- 7. Trig equation on [0, 2pi) with calculator ----------
s7 = asin(1 / 3); r2(s7, 0.34); r2(pi - s7, 2.80)
for x in (s7, pi - s7): ok(3 * sin(x), 1)
r2(pi + s7, 3.48); assert abs(3 * sin(pi + s7) - 1) > 1    # wrong quadrant (III)
r2(2 * pi - s7, 5.94); assert abs(3 * sin(2 * pi - s7) - 1) > 1  # cosine-style reflection
r2(degrees(s7), 19.47); r2(180 - degrees(s7), 160.53)    # degree mode, not in [0, 2pi)
zs7 = [2 * pi * i / 100000 for i in range(100000) if abs(3 * sin(2 * pi * i / 100000) - 1) < 1e-4]
assert all(min(abs(z - s7), abs(z - (pi - s7))) < 0.01 for z in zs7)
w7 = asin(0.75); r2(w7, 0.85); r2(pi - w7, 2.29)
QS.append(mc(S1, 'TRIG', 'Trig equation on [0, 2π)',
    'Use the calculator. Which list gives ALL solutions of ' + m(r'3\sin x=1') + ' on the interval ' + m(r'0\le x\lt2\pi') + '?',
    [m(r'x\approx0.34,\ 2.80'), m(r'x\approx0.34') + ' only', m(r'x\approx0.34,\ 3.48'), m(r'x\approx0.34,\ 5.94'), m(r'x\approx19.47,\ 160.53')],
    'sin x = 1/3. Sine is positive in quadrants I and II, so there are two answers: sin⁻¹(1/3) and π − sin⁻¹(1/3). RADIAN mode.',
    'Think of the unit circle as a Ferris wheel. Sine is your height. You are at the same height two times on each turn: once going up on the right side and once coming down on the left side.',
    dict(type='graph', x=[0, 6.3], y=[-4.5, 4.5], gx=0.785398, gy=1, fns=[dict(f='4*sin(x)', c='--force', l='4 sin x', lx=4.7)], hl=[dict(y='3', l='y = 3', c='--neg')], trace=dict(v=0.2, l='angle x', s=0.005),
         read="'x = '+nf(x,3)+': 4 sin x = '+nf(v[0],3)+(abs(v[0]-3)<0.02?" + YES + "a solution</b>':'')",
         tip='The example 4 sin x = 3. The wave crosses the red line twice between 0 and 2π. Find both.'),
    'Solve ' + m(r'4\sin x=3') + ' on ' + m(r'0\le x\lt2\pi') + '.',
    [('Divide by 4.', m(r'\sin x=0.75')),
     ('Calculator, RADIAN mode.', m(r'\sin^{-1}(0.75)\approx0.85')),
     ('Sine is also positive in quadrant II: subtract from π.', m(r'\pi-0.85\approx2.29')),
     ('Both are between 0 and 2π.', m(r'x\approx0.85,\ 2.29'))],
    m(r'x\approx0.85,\ 2.29'),
    [(m(r'\sin x=\frac13') + ', ' + m(r'\sin^{-1}\left(\frac13\right)\approx0.34'), 'This is the quadrant I answer.'),
     ('Quadrant II: ' + m(r'\pi-0.34\approx2.80') + '. Answer: ' + m(r'x\approx0.34,\ 2.80'), '"0.34 only" missed quadrant II. 3.48 (π + 0.34) is in quadrant III where sine is negative. 5.94 (2π − 0.34) is the cosine rule, and sine is negative there. 19.47 and 160.53 are in DEGREES, not on 0 to 2π.')],
    K_TEQ + ' For ' + m(r'\sin x=k\gt0') + ': ' + m(r'x=\sin^{-1}k') + ' and ' + m(r'x=\pi-\sin^{-1}k') + '.',
    'Sine positive: quadrants I and II. Second answer = π minus the first.', calc=True))

# ---------- 8. Exponential equation (numeric entry) ----------
t8 = log(8) / 0.3; r2(t8, 6.93); ok(5 * exp(0.3 * t8), 40)
r2(log(40) / 0.3 - 0, 12.30); r2(log(35) / 0.3, 11.85)   # slips: ln 40, or 40 - 5
t8w = log(8) / 0.5; r2(t8w, 4.16); ok(3 * exp(0.5 * t8w), 24)
QS.append(ne(S1, 'ALG', 'Exponential equation with ln',
    'Solve ' + m('5e^{0.3t}=40') + ' for t. Enter your answer rounded to 2 decimal places.',
    t8, 0.01, '6.93',
    'Divide by 5 first: e^(0.3t) = 8. Then take ln of both sides: 0.3t = ln 8.',
    'The variable is stuck up in the exponent like a kite in a tree. ln is the ladder that brings it down. But first clear away the 5 in front, by dividing.',
    dict(type='graph', x=[0, 6], y=[0, 40], gx=1, gy=5, fns=[dict(f='3*exp(0.5*x)', c='--force', l='3e^(0.5t)', lx=5.2)], hl=[dict(y='24', l='y = 24', c='--neg')], trace=dict(v=1, l='t', s=0.01),
         read="'t = '+nf(x,2)+': 3e^(0.5t) = '+nf(v[0],3)+(abs(v[0]-24)<0.15?" + YES + "equals 24</b>':'')",
         tip='The example 3e^(0.5t) = 24. Slide t until the curve meets the red line.'),
    'Solve ' + m('3e^{0.5t}=24') + '. Round to 2 decimal places.',
    [('Divide by 3.', m('e^{0.5t}=8')),
     ('Take ln of both sides. ln undoes e.', m(r'0.5t=\ln8')),
     ('Divide by 0.5.', m(r't=\frac{\ln8}{0.5}')),
     ('Calculator.', m(r't\approx4.16'))],
    m(r't\approx4.16'),
    [(m('e^{0.3t}=8') + ', so ' + m(r'0.3t=\ln8'), 'Divide by 5 BEFORE taking ln.'),
     (m(r't=\frac{\ln8}{0.3}\approx6.93') + '. Type 6.93.', 'Common slips: ln 40 ÷ 0.3 ≈ 12.30 (took ln before dividing by 5), or ln 35 ÷ 0.3 ≈ 11.85 (subtracted 5 instead of dividing).')],
    m(r'ae^{kt}=c') + ': divide by a, take ln, divide by k. ' + m(r't=\frac{\ln(c/a)}{k}'),
    'Peel the outside off first (the 5), then use ln.', calc=True))

# ---------- 9. Hole of a rational function ----------
f9 = lambda x: (x * x - 25) / (x * x - 2 * x - 15)
ok(5 * 5 - 25, 0); ok(5 * 5 - 10 - 15, 0); ok((5 + 5) / (5 + 3), Fr(5, 4)); ok(f9(5 + 1e-7), 1.25, 1e-5)
ok((-3) ** 2 - 2 * (-3) - 15, 0); assert (-3) ** 2 - 25 != 0       # x = -3 is a vertical asymptote, not a hole
ok(f9(-5), 0); ok(f9(1e8), 1, 1e-6)                                 # (-5, 0) is the x-intercept, y = 1 is the HA
ok((7 + 7) / (7 + 3), 1.4); ok(7 * 7 - 4 * 7 - 21, 0); ok(49 - 49, 0)
QS.append(mc(S1, 'REP', 'Holes vs. asymptotes',
    'The graph of ' + m(r'f(x)=\frac{x^2-25}{x^2-2x-15}') + ' has a hole. What are the coordinates of the hole?',
    [m(r'\left(5,\ \frac54\right)'), m(r'(5,\ 0)'), m(r'(5,\ 1)'), m(r'(-5,\ 0)'), m(r'(-3,\ 1)')],
    'Factor: x² − 25 = (x − 5)(x + 5) and x² − 2x − 15 = (x − 5)(x + 3). Cancel (x − 5), then put x = 5 into what is left.',
    'A hole is like a missing tile in a sidewalk: the path goes right up to it and continues after it, but that one spot is empty. To find where the tile WOULD be, use the simplified formula.',
    dict(type='graph', x=[-8, 10], y=[-6, 8], gx=1, gy=1, fns=[dict(f='(x+7)/(x+3)', c='--force')], vl=[dict(x=-3, l='wall x = −3')], hl=[dict(y='1', l='y = 1', c='--ke')],
         pts=[dict(x=7, y=1.4, l='hole (7, 1.4)', c='--force', hole=True)], trace=dict(v=2, l='move x', s=0.01),
         read="'x = '+nf(x,2)+': y = '+nf(v[0],3)+(abs(x-7)<0.01?' <b style=\"color:var(--neg)\">x = 7: the original gives 0 ÷ 0, so there is a hole</b>':'')",
         tip='The example. Move x near 7: the curve goes right over the open dot. Move x near −3: the curve shoots off (a wall).'),
    'Find the hole of ' + m(r'g(x)=\frac{x^2-49}{x^2-4x-21}') + '.',
    [('Factor the top and bottom.', m(r'\frac{(x-7)(x+7)}{(x-7)(x+3)}')),
     ('(x − 7) is on top AND bottom: it cancels. Hole at x = 7.', m(r'\frac{x+7}{x+3}')),
     ('Put x = 7 into the simplified form for the y value.', m(r'\frac{7+7}{7+3}=\frac{14}{10}=1.4')),
     ('(x + 3) stays on the bottom: that is a wall, not a hole.', 'Hole at ' + m(r'(7,\ 1.4)'))],
    m(r'(7,\ 1.4)'),
    [(m(r'\frac{(x-5)(x+5)}{(x-5)(x+3)}=\frac{x+5}{x+3}') + '. (x − 5) cancels, so the hole is at x = 5.', 'A canceled factor makes a hole. A factor left on the bottom makes a vertical asymptote.'),
     ('y value: ' + m(r'\frac{5+5}{5+3}=\frac{10}{8}=\frac54') + '. Hole at ' + m(r'\left(5,\ \frac54\right)'), '(5, 0) plugged 5 into the top only. (5, 1) used the horizontal asymptote y = 1 as the height. (−5, 0) is the x-intercept. x = −3 is the vertical asymptote, so (−3, 1) is not on the graph at all.')],
    K_RAT, E_RAT))

# ---------- 10. Circle from general form ----------
h10, k10 = 3, -5; rr10 = -18 + 9 + 25; ok(rr10, 16); ok(sqrt(rr10), 4)
for t in [0.3, 1.7, 4.0]:
    X, Y = 3 + 4 * cos(t), -5 + 4 * sin(t); ok(X * X + Y * Y - 6 * X + 10 * Y + 18, 0)
ok(sqrt(18 + 9 + 25), sqrt(52))                         # added 18 instead of subtracting
assert (-3, 5) != (h10, k10)                             # sign slip on the center
ok(4 + 16 - 11, 9)
QS.append(mc(S1, 'GEO', 'Circle: complete the square',
    'What are the center and radius of the circle ' + m('x^2+y^2-6x+10y+18=0') + '?',
    ['center ' + m('(3,\\ -5)') + ', radius 4', 'center ' + m('(-3,\\ 5)') + ', radius 4', 'center ' + m('(3,\\ -5)') + ', radius 16',
     'center ' + m('(3,\\ -5)') + ', radius ' + m(r'\sqrt{18}'), 'center ' + m('(3,\\ -5)') + ', radius ' + m(r'\sqrt{52}')],
    'Group x terms and y terms. Half of −6 is −3, squared is 9. Half of 10 is 5, squared is 25. Add 9 and 25 to both sides and move the 18 over.',
    'The equation is a messy room. Completing the square is folding the clothes into two neat piles, (x − h)² and (y − k)². Then you can read the center and the radius right off the labels.',
    dict(type='graph', x=[-8, 6], y=[-2, 10], gx=1, gy=1,
         params=[dict(n='h', l='center h', min=-5, max=5, s=1, v=0), dict(n='k', l='center k', min=-2, max=8, s=1, v=2), dict(n='r', l='radius r', min=1, max=6, s=1, v=1)],
         fns=[dict(f='p.k+sqrt(p.r*p.r-(x-p.h)**2)', c='--force'), dict(f='p.k-sqrt(p.r*p.r-(x-p.h)**2)', c='--force')],
         pts=[dict(x='p.h', y='p.k', l='center', c='--ke')],
         read="'(x − ('+nf(p.h,0)+'))² + (y − ('+nf(p.k,0)+'))² = '+nf(p.r*p.r,0)+(p.h==-2&&p.k==4&&p.r==3?" + YES + "matches the example!</b>':' Set the sliders to match the example.')",
         tip='The example ends as (x + 2)² + (y − 4)² = 9. Set h, k and r to draw it.'),
    'Find the center and radius of ' + m('x^2+y^2+4x-8y+11=0') + '.',
    [('Group and move the number.', m('(x^2+4x)+(y^2-8y)=-11')),
     ('Half of 4 is 2, squared 4. Half of −8 is −4, squared 16. Add both to both sides.', m('(x^2+4x+4)+(y^2-8y+16)=-11+4+16')),
     ('Fold into squares.', m('(x+2)^2+(y-4)^2=9')),
     ('Center: flip the signs. Radius: square root.', 'center ' + m('(-2,\\ 4)') + ', radius 3')],
    'center ' + m('(-2,\\ 4)') + ', radius 3',
    [(m('(x^2-6x+9)+(y^2+10y+25)=-18+9+25'), 'Add the same 9 and 25 to the right side to stay balanced.'),
     (m('(x-3)^2+(y+5)^2=16') + ': center ' + m('(3,\\ -5)') + ', radius ' + m(r'\sqrt{16}=4'), '(−3, 5) forgot that (x − h) flips the sign. Radius 16 forgot the square root. √18 used the 18 from the equation. √52 added 18 instead of subtracting it.')],
    K_CIR + ' Complete the square: add (half of the x number)² and (half of the y number)² to BOTH sides.',
    'Half it, square it, add it to both sides.'))

# ---------- 11. Composition and inverse from tables ----------
F = {0: 3, 1: 4, 2: 0, 3: 1, 4: 2}; G = {0: 4, 1: 2, 2: 3, 3: 0, 4: 1}
Finv = {v: k for k, v in F.items()}; assert len(Finv) == 5
ans11 = F[G[2]] + Finv[4]; ok(ans11, 2)
ok(G[F[2]] + Finv[4], 5)                                 # did g(f(2)) instead of f(g(2))
ok(F[G[2]] + F[4], 3)                                    # read f^-1(4) as f(4)
ok(F[G[2]] + 1 / F[4], 1.5)                              # read f^-1(4) as 1 / f(4)
ok(G[F[2]] + F[4], 6)                                    # both slips
Fw = {0: 2, 1: 0, 2: 4, 3: 1, 4: 3}; Gw = {0: 1, 1: 3, 2: 0, 3: 4, 4: 2}
Fwi = {v: k for k, v in Fw.items()}; ok(Gw[Fw[1]] + Fwi[3], 5)
QS.append(mc(S1, 'FUN', 'Composition and inverse from a table',
    'The table gives values of the functions f and g. The function f has an inverse.' + tbl([('x', [0, 1, 2, 3, 4]), (m('f(x)'), [3, 4, 0, 1, 2]), (m('g(x)'), [4, 2, 3, 0, 1])]) + 'What is the value of ' + m('f(g(2))+f^{-1}(4)') + '?',
    ['2', '5', '3', '1.5', '6'],
    'f(g(2)): find g(2) in the table first, then put that answer into f. f⁻¹(4): look in the f ROW for the output 4 and read the x above it.',
    'Two vending machines in a row. f(g(2)) means put 2 into machine g, take what comes out, and feed it into machine f. f⁻¹(4) asks the opposite question: which button on machine f gives you a 4?',
    dict(type='machine', x=[0, 4, 1, 1], rows=[dict(l='f then g', ops=[dict(l='f', f='[2,0,4,1,3][x]'), dict(l='g', f='[1,3,0,4,2][x]')]), dict(l='f only', ops=[dict(l='f', f='[2,0,4,1,3][x]')])],
         note='Example tables. f: 0→2, 1→0, 2→4, 3→1, 4→3. g: 0→1, 1→3, 2→0, 3→4, 4→2. Slide x to see which input makes f give 3.',
         tip='Top row: g(f(x)). Bottom row: f(x) alone, use it to find f⁻¹(3).'),
    'Example tables: f(0..4) = 2, 0, 4, 1, 3 and g(0..4) = 1, 3, 0, 4, 2. Find ' + m('g(f(1))+f^{-1}(3)') + '.',
    [('Inside first: f(1).', m('f(1)=0')),
     ('Feed it to g.', m('g(f(1))=g(0)=1')),
     ('f⁻¹(3): which x makes f(x) = 3? Look in the f row for 3.', m('f(4)=3') + ', so ' + m('f^{-1}(3)=4')),
     ('Add.', m('1+4=5'))],
    '5',
    [(m('g(2)=3') + ', so ' + m('f(g(2))=f(3)=1'), 'Work from the inside out: g first, then f.'),
     ('In the f row, 4 sits under ' + m('x=1') + ', so ' + m('f^{-1}(4)=1') + '. Total ' + m('1+1=2'), '5 did g(f(2)) = 4 instead of f(g(2)). 3 used f(4) = 2 instead of f⁻¹(4). 1.5 read f⁻¹(4) as 1 ÷ f(4). 6 made both slips.')],
    K_FUN + ' f⁻¹ is not 1 ÷ f.', E_FUN))

# ---------- 12. Which model fits a table best ----------
X12 = [0, 1, 2, 3, 4]; Y12 = [3.0, 4.5, 6.8, 10.1, 15.2]
sse = lambda f: sum((f(x) - y) ** 2 for x, y in zip(X12, Y12))
mx = sum(X12) / 5; my = sum(Y12) / 5
sl = sum((x - mx) * (y - my) for x, y in zip(X12, Y12)) / sum((x - mx) ** 2 for x in X12); ic = my - sl * mx
r2(sl, 3.0); r2(ic, 1.92)
cands = {'exp': lambda x: 3 * 1.5 ** x, 'swap': lambda x: 1.5 * 3 ** x, 'decay': lambda x: 3 * 0.5 ** x,
         'lin': lambda x: 1.92 + 3.0 * x, 'lin2': lambda x: 3 + 1.5 * x}
best = min(cands, key=lambda k: sse(cands[k])); assert best == 'exp'
assert sse(cands['exp']) < 0.01 and all(sse(cands[k]) > 2 for k in cands if k != 'exp')
XW = [0, 1, 2, 3, 4]; YW = [2, 2.6, 3.4, 4.4, 5.7]; assert sum(abs(2 * 1.3 ** x - y) for x, y in zip(XW, YW)) < 0.1
QS.append(mc(S1, 'MOD', 'Choose the best model from a table',
    'The table shows data collected in an experiment.' + tbl([('x', X12), ('y', Y12)]) + 'Which function models the data best?',
    [m('y=3(1.5)^x'), m('y=1.5(3)^x'), m('y=3(0.5)^x'), m('y=1.92+3x'), m('y=3+1.5x')],
    'Look at the ratios: 4.5 ÷ 3 = 1.5, 6.8 ÷ 4.5 ≈ 1.5, 10.1 ÷ 6.8 ≈ 1.5. Same ratio means exponential. Or use the calculator: run ExpReg, or put each choice in Y1 and compare with the table.',
    'If the numbers grow by ADDING about the same amount each step, it is a line. If they grow by MULTIPLYING by about the same number each step, it is exponential. Here the jumps keep getting bigger: 1.5, 2.3, 3.3, 5.1. That is the sign of multiplying.',
    dict(type='graph', x=[-0.3, 4.5], y=[0, 7], gx=1, gy=1,
         params=[dict(n='a', l='start a', min=1, max=4, s=0.1, v=1.5), dict(n='b', l='multiplier b', min=0.5, max=2, s=0.05, v=1.0)],
         fns=[dict(f='p.a*p.b**x', c='--force')],
         pts=[dict(x=0, y=2, c='--ke'), dict(x=1, y=2.6, c='--ke'), dict(x=2, y=3.4, c='--ke'), dict(x=3, y=4.4, c='--ke'), dict(x=4, y=5.7, c='--ke')],
         read="'Total miss = '+nf([2,2.6,3.4,4.4,5.7].reduce((s,y,i)=>s+abs(p.a*pow(p.b,i)-y),0),2)+([2,2.6,3.4,4.4,5.7].reduce((s,y,i)=>s+abs(p.a*pow(p.b,i)-y),0)<0.12?" + YES + "Great fit!</b>':' Make the total miss as small as you can.')",
         tip='Example data: 2, 2.6, 3.4, 4.4, 5.7. Slide a and b until the curve goes through all the dots.'),
    'Which model fits x = 0, 1, 2, 3, 4 and y = 2, 2.6, 3.4, 4.4, 5.7?',
    [('Check differences: 0.6, 0.8, 1.0, 1.3. Not the same, so not a line.', ''),
     ('Check ratios: 2.6 ÷ 2 = 1.3, 3.4 ÷ 2.6 ≈ 1.3, 4.4 ÷ 3.4 ≈ 1.3.', 'Same ratio: exponential, b ≈ 1.3'),
     ('The start (x = 0) is a.', m('a=2')),
     ('Check x = 4.', m(r'2(1.3)^4\approx5.71') + ', very close to 5.7')],
    m('y=2(1.3)^x'),
    [('Ratios are all about 1.5 and the value at x = 0 is 3, so ' + m('y=3(1.5)^x') + '.', 'Check: 3(1.5)⁴ ≈ 15.19, almost exactly 15.2.'),
     ('So ' + m('y=3(1.5)^x'), '1.5(3)^x swapped a and b: at x = 4 it gives 121.5. 3(0.5)^x shrinks, but the data grows. y = 1.92 + 3x is the best LINE, but it misses by about 1 at the ends and in the middle. y = 3 + 1.5x adds 1.5 each time, which only fits the first step.')],
    K_EXP + ' Equal differences: linear. Equal ratios: exponential.',
    'Divide neighbors. Same answer every time means exponential.', calc=True))

assert len(QS) == 12
for q in QS:
    for s_ in [q['q'], q['h'], q['kid'], q['key'], q['easy']] + q.get('opts', []):
        assert '\u2014' not in s_
print('real_qs_a OK', len(QS))
for i, q in enumerate(QS, 1):
    print(i, q['topic'], '|', q['opts'][0] if 'opts' in q else q['show'])
