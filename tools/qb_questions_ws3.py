# Question definitions for tools/qb_gen_ws3.py (exec'd there). Q(code, diff, type, text, setup, show, steps, ans, ...)
# diff: 1 easy, 2 medium, 3 hard. Setup snippets avoid single quotes (they are pasted into a shell command).

# ---------------------------------------------------------------- UNI (M4)
U = bank("UNI", "M4", "R3.c.iv")
Q(U,1,"calc","A 12 V battery is connected across a 48 Ω resistor. What current flows?",
  "V=12; R=48; I=V/R","I","I = V / R = 12 V / 48 Ω = {I:g} A.","{I:g} A")
Q(U,1,"calc","A resistor has 9.0 V across it and carries 0.30 A. What is its resistance?",
  "V=9.0; I=0.30; R=V/I","R","R = V / I = 9.0 V / 0.30 A = {R:g} Ω.","{R:g} Ω")
Q(U,1,"calc","A current of 25 mA flows through a 200 Ω resistor. What voltage is across the resistor?",
  "I=0.025; R=200; V=I*R","V","Convert 25 mA = 0.025 A. V = I·R = 0.025 A × 200 Ω = {V:g} V.","{V:g} V")
Q(U,1,"calc","A steady current of 2.0 A flows for 30 s. How much charge passes a point in the wire?",
  "I=2.0; t=30; Q=I*t","Q","Q = I·t = 2.0 A × 30 s = {Q:g} C.","{Q:g} C")
Q(U,1,"calc","A 12 V battery drives 0.50 A through a lamp. What power does the lamp use?",
  "V=12; I=0.50; P=V*I","P","P = I·V = 0.50 A × 12 V = {P:g} W.","{P:g} W")
Q(U,1,"calc","A 20 Ω resistor has 10 V across it. What power does it dissipate?",
  "V=10; R=20; P=V**2/R","P","P = V²/R = (10 V)² / 20 Ω = 100 / 20 = {P:g} W.","{P:g} W")
Q(U,1,"calc","A 60 W lamp is left on for 5.0 hours. How many kilowatt-hours of energy does it use?",
  "P=60; t=5.0; E=P/1000*t","E","Convert 60 W = 0.060 kW. E = P·t = 0.060 kW × 5.0 h = {E:g} kWh.","{E:g} kWh")
Q(U,1,"mc","The same resistor is connected first to 3.0 V, then to 6.0 V. By what factor does the current change?",
  "k=6.0/3.0","k","Ohm's law: I = V/R, and R is fixed, so I is proportional to V. Doubling V doubles I (factor {k:g}).",
  "{letter}. ×{k:g}", opts=["×{k:g}","×4","×½","no change"])
Q(U,1,"mc","In a copper wire carrying a current, the moving electrons travel:\n",
  "pass","''","Conventional current is defined from + to −, but electrons are negative, so they move from − to + (opposite).",
  "{letter}. in the direction opposite to conventional current",
  opts=["in the direction opposite to conventional current","in the same direction as conventional current","back and forth in a DC circuit","at close to the speed of light"],
  concept=True)
# (fix concept show/ setup handled by concept flag)
Q(U,2,"calc","A 1500 W heater runs for 4.0 h. Electricity costs $0.12 per kWh. What is the cost?",
  "E=1.5*4.0; cost=E*0.12","E, cost","E = P·t = 1.5 kW × 4.0 h = {E:g} kWh. Cost = {E:g} kWh × $0.12 = ${cost:.2f}.","${cost:.2f}")
Q(U,2,"calc","A lamp is rated 40 W at 120 V. What is its resistance when it is working normally?",
  "R=120**2/40","R","R = V²/P = (120 V)² / 40 W = 14400 / 40 = {R:g} Ω.","{R:g} Ω")
Q(U,2,"calc","A toaster is rated 1800 W at 120 V. What current does it draw?",
  "I=1800/120","I","I = P / V = 1800 W / 120 V = {I:g} A.","{I:g} A")
Q(U,2,"calc","Wire B is made of the same metal as wire A, but is 4 times as long and has twice the cross-sectional area. If wire A has resistance R, what is the resistance of wire B (as a multiple of R)?",
  "k=4/2","k","R = ρL/A. L ×4 makes R ×4; A ×2 makes R ÷2. Net factor = 4/2 = {k:g}.","{k:g}R")
Q(U,2,"calc","Wire B has the same length and metal as wire A, but its diameter is 3 times as large. By what factor is its resistance divided?",
  "k=3**2","k","Area is proportional to diameter squared, so area ×{k:g}. R = ρL/A is divided by {k:g}.","÷{k:g}")
Q(U,2,"calc","A battery is marked 2500 mAh at 3.6 V. How much energy does it store, in watt-hours?",
  "Ah=2.5; E=3.6*Ah","E","2500 mAh = 2.5 Ah. E = V × Ah = 3.6 V × 2.5 Ah = {E:g} Wh.","{E:g} Wh")
Q(U,2,"calc","A 2400 mAh battery powers a gadget that draws a steady 80 mA. How long will it run?",
  "t=2400/80","t","Runtime = capacity / current = 2400 mAh / 80 mA = {t:g} h.","{t:g} h")
Q(U,2,"calc","A motor draws 50 W of electrical power and delivers 35 W of mechanical power. What is its efficiency, and how much power is lost as heat?",
  "eff=35/50*100; loss=50-35","eff, loss","Efficiency = P_out / P_in = 35 / 50 = 0.70 = {eff:g} %. Lost power = 50 − 35 = {loss:g} W.","Efficiency {eff:g} %, heat {loss:g} W")
Q(U,2,"ranking","Three resistors of 3.0 Ω, 6.0 Ω and 12 Ω are each connected, one at a time, across the same 12 V battery. Rank them from most power to least power, and give each power.",
  "P3=12**2/3; P6=12**2/6; P12=12**2/12","P3, P6, P12","With the same V, use P = V²/R, so the smallest resistance gets the most power. 3.0 Ω: 144/3 = {P3:g} W; 6.0 Ω: 144/6 = {P6:g} W; 12 Ω: 144/12 = {P12:g} W.",
  "3.0 Ω ({P3:g} W) > 6.0 Ω ({P6:g} W) > 12 Ω ({P12:g} W)")
Q(U,2,"calc","A resistor dissipates 8.0 W. The voltage across it is cut in half (resistance unchanged). What is the new power?",
  "P=8.0/2**2","P","P = V²/R, so halving V divides P by 2² = 4. New P = 8.0 / 4 = {P:g} W.","{P:g} W")
Q(U,2,"calc","A resistor dissipates 4.0 W. The current through it is tripled (resistance unchanged). What is the new power?",
  "P=4.0*3**2","P","P = I²R, so tripling I multiplies P by 3² = 9. New P = 4.0 × 9 = {P:g} W.","{P:g} W")
Q(U,2,"calc","A 1200 W microwave oven runs for 90 s. How many joules of energy does it use?",
  "E=1200*90","E","E = P·t = 1200 W × 90 s = {E:g} J.","{E:d} J".replace("{E:d}","{E:.0f}"))
Q(U,2,"mc","How many joules are in 0.50 kWh?  (1 kWh = 3 600 000 J)",
  "E=0.50*3600000","E","E = 0.50 × 3 600 000 J = {E:.0f} J.","{letter}. {E:.0f} J",
  opts=["{E:.0f}","1800","18000","3600000"])
Q(U,2,"calc","On a graph of current (vertical) against voltage (horizontal) for a resistor, the line passes through the point (6.0 V, 0.20 A). What is the resistance? (The line is straight and starts at the origin.)",
  "R=6.0/0.20","R","For an ohmic resistor, R = V / I = 6.0 / 0.20 = {R:g} Ω. (The slope of this graph is 1/R.)","{R:g} Ω")
Q(U,2,"calc","A current of 40 mA flows for 5.0 minutes. How much charge flows?",
  "I=0.040; t=5.0*60; Q=I*t","Q","Convert: 40 mA = 0.040 A, 5.0 min = 300 s. Q = I·t = 0.040 × 300 = {Q:g} C.","{Q:g} C")
Q(U,3,"calc","An old 60 W bulb is replaced by an 8 W LED. Each is on 5.0 h a day for 30 days. Electricity costs $0.15 per kWh. How much money is saved?",
  "dE=(60-8)/1000*5.0*30; s=dE*0.15","dE, s","Power saved = 60 − 8 = 52 W = 0.052 kW. Energy saved = 0.052 kW × (5.0 h × 30) = {dE:g} kWh. Money saved = {dE:g} × $0.15 = ${s:.2f}.","${s:.2f}")
Q(U,3,"calc","A resistor is rated 0.25 W and has resistance 100 Ω. What is the largest current it can carry without exceeding its power rating? What voltage is across it at that current?",
  "I=(0.25/100)**0.5; V=I*100","I, V","P = I²R, so I = √(P/R) = √(0.25/100) = √0.0025 = {I:g} A. Then V = I·R = {I:g} × 100 = {V:g} V.","{I:g} A and {V:g} V")
Q(U,3,"calc","A 3.7 V, 3000 mAh battery powers a 5.0 W device through a converter that is 85 % efficient (so only 85 % of the stored energy reaches the device). How many hours does the device run?",
  "E=3.7*3.0; usable=E*0.85; t=usable/5.0","E, usable, t","Stored energy = V × Ah = 3.7 × 3.0 = {E:g} Wh. Usable = {E:g} × 0.85 = {usable:.3f} Wh. Time = Wh / W = {usable:.3f} / 5.0 = {t:.3f} h (about 1.89 h).","{t:.3g} h")
Q(U,3,"calc","A resistor has voltage V across it and resistance R. Then the voltage is doubled and the resistance is halved. If the original power was 3.0 W, what is the new power?",
  "P=3.0*2**2/0.5","P","P = V²/R. V ×2 gives ×4; R ×½ gives ×2 more. Total ×8. New P = 3.0 × 8 = {P:g} W.","{P:g} W")
Q(U,3,"calc","A 1500 W heater is made for 120 V. Its resistance does not change. What power does it use if it is connected to 60 V instead?",
  "R=120**2/1500; P=60**2/R","R, P","R = V²/P = 14400/1500 = {R:g} Ω. At 60 V: P = V²/R = 3600/{R:g} = {P:g} W. (Half the voltage gives a quarter of the power: 1500/4 = 375.)","{P:g} W")
Q(U,3,"calc","A power bank stores 5000 mAh at 3.7 V. Charging it from the wall uses its full stored energy, at $0.15 per kWh. What does it cost to charge it from empty 100 times?",
  "E=3.7*5.0/1000; cost=100*E*0.15","E, cost","One charge = 3.7 V × 5.0 Ah = 18.5 Wh = {E:g} kWh. 100 charges = {E:g} × 100 = 1.85 kWh. Cost = 1.85 × $0.15 = ${cost:.2f}.","${cost:.2f}")

# ---------------------------------------------------------------- DCC (M5)
D = bank("DCC", "M5", "R3.c.v")
Q(D,1,"calc","Resistors of 100 Ω, 150 Ω and 250 Ω are connected in series. What is the total resistance?",
  "R=100+150+250","R","Series resistances add: 100 + 150 + 250 = {R:g} Ω.","{R:g} Ω")
Q(D,1,"calc","Two 60 Ω resistors are connected in parallel. What is the equivalent resistance?",
  "R=60*60/(60+60)","R","Product over sum: (60 × 60)/(60 + 60) = 3600/120 = {R:g} Ω. (Two equal resistors: half of one.)","{R:g} Ω")
Q(D,1,"calc","A 6.0 Ω resistor and a 3.0 Ω resistor are in parallel. What is the equivalent resistance?",
  "R=6.0*3.0/(6.0+3.0)","R","Product over sum: (6.0 × 3.0)/(6.0 + 3.0) = 18/9.0 = {R:g} Ω (smaller than 3.0 Ω, as it must be).","{R:g} Ω")
Q(D,1,"calc","A 12 V battery is connected across a 4.0 Ω and an 8.0 Ω resistor in series. What current flows from the battery?",
  "R=4.0+8.0; I=12/R","R, I","R_eq = 4.0 + 8.0 = {R:g} Ω. I = V / R_eq = 12 / {R:g} = {I:g} A.","{I:g} A")
Q(D,1,"calc","A 9.0 V battery is connected across three resistors in parallel. One of them is 18 Ω. What current flows through that 18 Ω resistor?",
  "I=9.0/18","I","In parallel every branch has the full 9.0 V. I = V/R = 9.0/18 = {I:g} A.","{I:g} A")
Q(D,1,"calc","Five identical 100 Ω resistors are connected in parallel. What is the equivalent resistance?",
  "R=100/5","R","n equal resistors in parallel: R/n = 100/5 = {R:g} Ω.","{R:g} Ω")
Q(D,1,"calc","A 10 V source is connected across a 1.0 kΩ resistor in series with a 4.0 kΩ resistor. What voltage is across the 4.0 kΩ resistor?",
  "V=10*4.0/(1.0+4.0)","V","Voltage divider: V = 10 × 4.0/(1.0 + 4.0) = 10 × 0.80 = {V:g} V.","{V:g} V")
Q(D,1,"mc","Which of these could be the equivalent resistance of a 10 Ω and a 40 Ω resistor connected in parallel?",
  "R=10*40/(10+40)","R","Parallel R_eq must be smaller than the smallest resistor (10 Ω), and product over sum gives 400/50 = {R:g} Ω.",
  "{letter}. {R:g} Ω", opts=["{R:g}","25","50","12"] if False else ["{R:g}","25","50","12"])
Q(D,1,"calc","A current of 2.0 A flows through a 5.0 Ω resistor. What power does it dissipate?",
  "P=2.0**2*5.0","P","P = I²R = (2.0)² × 5.0 = 4.0 × 5.0 = {P:g} W.","{P:g} W")
Q(D,1,"calc","A 12 V battery is connected across two resistors in parallel, 6.0 Ω and 12 Ω (the whole circuit). What total power does the battery supply?",
  "R=par(6.0,12); P=12**2/R","R, P","R_eq = (6.0 × 12)/(18) = {R:g} Ω. P = V²/R_eq = 144/{R:g} = {P:g} W.","{P:g} W")
Q(D,1,"calc","A 12 V battery, a lamp and a switch are in one loop. The switch is open. What voltage would a voltmeter placed across the open switch read? (Answer in volts.)",
  "V=12","V","With the switch open there is no current, so there is no voltage drop across the lamp; the full battery voltage appears across the gap: {V:g} V.","{V:g} V")
Q(D,1,"calc","A 6.0 Ω resistor in series with a 12 Ω resistor are connected to a 9.0 V battery. What voltage is across the 12 Ω resistor?",
  "V=9.0*12/(6.0+12)","V","Voltage divider: 9.0 × 12/(6.0 + 12) = 9.0 × 12/18 = {V:g} V.","{V:g} V")
Q(D,2,"calc","Resistors of 10 Ω, 20 Ω and 30 Ω are in series across 18 V. What is the voltage across the 20 Ω resistor?",
  "I=18/(10+20+30); V=I*20","I, V","R_eq = 60 Ω; I = 18/60 = {I:g} A; V = I·R = {I:g} × 20 = {V:g} V.","{V:g} V")
Q(D,2,"calc","Resistors of 12 Ω, 6.0 Ω and 4.0 Ω are connected in parallel. What is the equivalent resistance?",
  "R=par(12,6.0,4.0)","R","1/R = 1/12 + 1/6.0 + 1/4.0 = (1 + 2 + 3)/12 = 6/12 = 1/2, so R = {R:g} Ω.","{R:g} Ω")
Q(D,2,"calc","A total current of 3.0 A flows into a parallel pair, 20 Ω and 30 Ω. How much of it goes through the 20 Ω resistor?",
  "I=3.0*30/(20+30)","I","Current divider: the OTHER resistor goes on top. I = 3.0 × 30/(20 + 30) = {I:g} A. (The rest, 1.2 A, takes the 30 Ω path.)","{I:g} A")
Q(D,2,"calc","A 32 V battery has R1 = 8.0 Ω in series with a parallel pair R2 = 12 Ω and R3 = 24 Ω. How much current leaves the battery?",
  "Rp=par(12,24); Re=8.0+Rp; I=32/Re","Rp, Re, I","R2 and R3 connect between the same two nodes, so they are parallel: (12 × 24)/36 = {Rp:g} Ω. That group is in series with R1: R_eq = 8.0 + {Rp:g} = {Re:g} Ω. I = 32/{Re:g} = {I:g} A.","{I:g} A")
Q(D,2,"calc","In the same circuit (32 V, R1 = 8.0 Ω in series with R2 = 12 Ω ‖ R3 = 24 Ω), what current flows through R3?",
  "Rp=par(12,24); I=32/(8.0+Rp); Vp=32-I*8.0; I3=Vp/24","I, Vp, I3","I_total = {I:g} A. Drop across R1 = {I:g} × 8.0 = 16 V, so the parallel group has 32 − 16 = {Vp:g} V. I3 = {Vp:g}/24 = {I3:.3f} A.","{I3:.3g} A")
Q(D,2,"calc","A 15 V source feeds R1 = 5.0 Ω in series with this group: R2 = 20 Ω in parallel with a branch containing R3 = 10 Ω and R4 = 10 Ω in series. What current flows through R4?",
  "Rb=10+10; Rp=par(20,Rb); Re=5.0+Rp; I=15/Re; Vp=15-I*5.0; I4=Vp/Rb","Rb, Rp, Re, I, Vp, I4","R3 and R4 are in one branch (series): {Rb:g} Ω. That branch is parallel with R2: 20 ‖ 20 = {Rp:g} Ω. R_eq = 5.0 + {Rp:g} = {Re:g} Ω; I = 15/{Re:g} = {I:g} A. Group voltage = 15 − 1.0×5.0 = {Vp:g} V. The R3-R4 branch carries {Vp:g}/20 = {I4:g} A, and the same current flows through R4.","{I4:g} A")
Q(D,2,"calc","What is the equivalent resistance of a 1.2 kΩ and a 4.0 kΩ resistor in parallel? (Give your answer in ohms, 3 significant figures.)",
  "R=par(1200,4000)","R","Product over sum: (1200 × 4000)/(5200) = {R:.0f} Ω (smaller than 1200 Ω).","{R:.3g} Ω")
Q(D,2,"calc","Two 10 Ω resistors in parallel are connected in series with a 15 Ω resistor across 12 V. What is the voltage across the 15 Ω resistor?",
  "Rp=par(10,10); Re=Rp+15; I=12/Re; V=I*15","Rp, Re, I, V","Parallel pair: 10 ‖ 10 = {Rp:g} Ω. R_eq = {Rp:g} + 15 = {Re:g} Ω. I = 12/{Re:g} = {I:g} A. V(15 Ω) = {I:g} × 15 = {V:g} V.","{V:g} V")
Q(D,2,"calc","Two bulbs, 6.0 Ω and 12 Ω, are in SERIES across a 9.0 V battery. What is the power of the brighter bulb?",
  "I=9.0/(6.0+12); P6=I**2*6.0; P12=I**2*12","I, P6, P12","I = 9.0/18 = {I:g} A in both. P = I²R: 6.0 Ω bulb {P6:g} W, 12 Ω bulb {P12:g} W. In series the larger resistor is brighter.","{P12:g} W (the 12 Ω bulb)")
Q(D,2,"calc","The same 6.0 Ω and 12 Ω bulbs are now in PARALLEL across 9.0 V. How many times more power does the 6.0 Ω bulb use than the 12 Ω bulb?",
  "P6=9.0**2/6.0; P12=9.0**2/12; k=P6/P12","P6, P12, k","Each bulb has 9.0 V. P = V²/R: 6.0 Ω: {P6:g} W; 12 Ω: {P12:g} W. Ratio = {k:g}. In parallel the smaller resistor is brighter.","{k:g} times")
Q(D,2,"calc","A 12 V battery drives R1 = 4.0 Ω in series with R2 = 8.0 Ω. A wire is then connected directly across R2 (a short circuit). What is the current from the battery now?",
  "I0=12/(4.0+8.0); I=12/4.0","I0, I","Before: 12/12 = {I0:g} A. The wire bypasses R2 (0 V across it), so only R1 is left: I = 12/4.0 = {I:g} A.","{I:g} A")
Q(D,2,"calc","Four 1.5 V cells are connected in series and attached to a 12 Ω resistor. What current flows?",
  "V=4*1.5; I=V/12","V, I","Cells in series add: 4 × 1.5 = {V:g} V. I = V/R = {V:g}/12 = {I:g} A.","{I:g} A")
Q(D,2,"calc","A battery has EMF 9.0 V and internal resistance 0.50 Ω. It is connected to a 4.0 Ω load. What is the terminal voltage across the load?",
  "I=9.0/(4.0+0.50); Vt=9.0-I*0.50","I, Vt","The internal resistance is in series with the load: R_total = 4.5 Ω; I = 9.0/4.5 = {I:g} A. V_terminal = EMF − I·r = 9.0 − 2.0 × 0.50 = {Vt:g} V.","{Vt:g} V")
Q(D,2,"calc","A 24 V source feeds a 30 Ω resistor in series with a 10 Ω resistor. A voltmeter is connected across the 10 Ω resistor. What does it read?",
  "V=24*10/(30+10)","V","Voltage divider: 24 × 10/40 = {V:g} V. (Voltmeters go in parallel with the part, and an ideal one does not change the current.)","{V:g} V")
Q(D,2,"calc","Four identical 60 Ω resistors are connected as two series pairs, and the two pairs are then connected in parallel. What is the equivalent resistance?",
  "Rs=60+60; R=par(Rs,Rs)","Rs, R","Each series pair is {Rs:g} Ω; two equal branches in parallel give half: {R:g} Ω.","{R:g} Ω")
Q(D,2,"calc","A 20 Ω resistor is connected in parallel with an unknown resistor R_x, and the pair has an equivalent resistance of 12 Ω. What is R_x?",
  "Rx=1/(1/12-1/20); chk=par(20,Rx)","Rx, chk","1/R_x = 1/12 − 1/20 = (5 − 3)/60 = 2/60, so R_x = {Rx:g} Ω. Check: 20 ‖ {Rx:g} = {chk:g} Ω.","{Rx:g} Ω")
Q(D,2,"calc","You need 3.0 V from a 12 V supply using a voltage divider. The bottom resistor is 1.0 kΩ. What top resistor is needed? (Give the answer in kΩ.)",
  "Rtop=1.0*(12-3.0)/3.0","Rtop","V_out = 12 × R_bot/(R_top + R_bot) = 3.0, so (R_top + 1.0)/1.0 = 12/3.0 = 4, R_top = {Rtop:g} kΩ.","{Rtop:g} kΩ")
Q(D,2,"calc","A 12 V battery drives a 6.0 Ω and a 6.0 Ω resistor in series. A third resistor, 12 Ω, is added in series. What is the new current?",
  "I0=12/12; I=12/(6.0+6.0+12)","I0, I","Before: 12/12 = {I0:g} A. After: R_eq = 24 Ω; I = 12/24 = {I:g} A. Adding a series resistor always lowers the current.","{I:g} A")
Q(D,2,"calc","A 12 V battery is connected across a 6.0 Ω resistor. A 12 Ω resistor is then added in PARALLEL with it. What is the new total current from the battery?",
  "I0=12/6.0; I=12/6.0+12/12","I0, I","Before: {I0:g} A. The 6.0 Ω branch still has 12 V and keeps its 2.0 A; the new 12 Ω branch adds 12/12 = 1.0 A. Total = {I:g} A. Adding a parallel branch always raises the total current.","{I:g} A")
Q(D,2,"calc","Two 1.0 kΩ resistors are in series across a 12 V supply. What power does EACH resistor dissipate? (Answer in milliwatts.)",
  "I=12/2000; P=I**2*1000*1000","I, P","I = 12/2000 = {I:g} A (6.0 mA). P = I²R = (0.0060)² × 1000 = 0.036 W = {P:g} mW.","{P:g} mW")
Q(D,3,"calc","A 9.0 V battery feeds a bridge network. R1 (100 Ω) from the + terminal to node L; R3 (300 Ω) from L to the − terminal; R2 (200 Ω) from + to node M; R4 (600 Ω) from M to −; R5 (50 Ω) connects L to M. R1/R2 = R3/R4, so the bridge is balanced and R5 carries no current. What is the total current from the battery, in mA?",
  "bal=(100/200==300/600); Rl=100+300; Rr=200+600; Re=par(Rl,Rr); I=9.0/Re*1000","bal, Rl, Rr, Re, I","Balanced check: 100/200 = 300/600 = 0.5 (True). L and M are at the same voltage, so R5 carries no current and can be removed. Left path 100 + 300 = {Rl:g} Ω; right path 200 + 600 = {Rr:g} Ω; in parallel {Re:.1f} Ω. I = 9.0/{Re:.1f} = {I:.1f} mA.","{I:.1f} mA")
Q(D,3,"calc","A 36 V source feeds R1 = 10 Ω in series with a group, which is in series with R5 = 10 Ω. The group is: R2 = 20 Ω in series with R3 = 20 Ω, in parallel with R4 = 40 Ω. What voltage is across R4?",
  "Rg=par(20+20,40); Re=10+Rg+10; I=36/Re; V4=I*Rg","Rg, Re, I, V4","R2 + R3 = 40 Ω, which is parallel with R4 = 40 Ω: group = {Rg:g} Ω. R_eq = 10 + {Rg:g} + 10 = {Re:g} Ω. I = 36/{Re:g} = {I:g} A. V4 = I × {Rg:g} = {V4:g} V.","{V4:g} V")
Q(D,3,"calc","A 30 V source feeds R1 = 10 Ω in series with the parallel pair R2 = 30 Ω and R3 = 15 Ω. How much power does R3 dissipate?",
  "Rp=par(30,15); I=30/(10+Rp); Vp=30-I*10; P3=Vp**2/15","Rp, I, Vp, P3","30 ‖ 15 = {Rp:g} Ω. R_eq = 20 Ω; I = {I:g} A. Group voltage = 30 − 1.5 × 10 = {Vp:g} V. P3 = V²/R = {Vp:g}²/15 = {P3:g} W.","{P3:g} W")
Q(D,3,"calc","A 30 V battery sends a total current of 5.0 A through a 10 Ω resistor in parallel with an unknown resistor R_x (nothing else is in the circuit). What is R_x?",
  "Re=30/5.0; Rx=1/(1/Re-1/10)","Re, Rx","R_eq = V/I = 30/5.0 = {Re:g} Ω. 1/R_x = 1/{Re:g} − 1/10 = (5 − 3)/30 = 1/15, so R_x = {Rx:g} Ω.","{Rx:g} Ω")
Q(D,3,"calc","Three identical 6.0 Ω bulbs: A is in series with the parallel pair B and C, all on 12 V. Bulb C burns out (open circuit). What is the power in bulb A after that?",
  "Rbc=par(6,6); I1=12/(6+Rbc); Pa1=I1**2*6; I2=12/(6+6); Pa2=I2**2*6","Rbc, I1, Pa1, I2, Pa2","Before: B ‖ C = {Rbc:g} Ω, R_eq = 9.0 Ω, I = {I1:.3f} A, P_A = {Pa1:.2f} W. After C opens: only B remains in series with A, R_eq = 12 Ω, I = {I2:g} A, P_A = {Pa2:g} W. Bulb A dims.","{Pa2:g} W (it was {Pa1:.1f} W before)")
Q(D,3,"calc","A lamp bank has 4 identical strings in parallel; each string is 3 lamps of 6.0 Ω in series. The bank is connected to a 9.0 V supply. What total power does the bank use?",
  "Rs=3*6.0; Re=Rs/4; I=9.0/Re; P=9.0*I","Rs, Re, I, P","Each string: 3 × 6.0 = {Rs:g} Ω. Four equal strings in parallel: {Rs:g}/4 = {Re:g} Ω. I = 9.0/{Re:g} = {I:g} A. P = V × I = {P:g} W.","{P:g} W")
Q(D,3,"calc","A battery's terminal voltage is 11.4 V when it supplies 3.0 A and 11.7 V when it supplies 1.0 A. Using V = EMF − I·r, find r and the EMF.",
  "r=(11.7-11.4)/(3.0-1.0); emf=11.7+1.0*r","r, emf","Two equations: 11.4 = EMF − 3.0r and 11.7 = EMF − 1.0r. Subtract: 0.3 = 2.0r, so r = {r:g} Ω. EMF = 11.7 + 1.0 × {r:g} = {emf:g} V.","r = {r:g} Ω, EMF = {emf:g} V")
Q(D,3,"calc","A 12 V source has R1 = 2.0 kΩ on top and R2 = 2.0 kΩ on the bottom (a voltage divider). A 2.0 kΩ load is connected across R2. What is the output voltage across the load?",
  "unl=12*2.0/(2.0+2.0); Rl=par(2.0,2.0); V=12*Rl/(2.0+Rl)","unl, Rl, V","Unloaded the output would be {unl:g} V. With the load, R2 ‖ load = {Rl:g} kΩ, so V = 12 × {Rl:g}/(2.0 + {Rl:g}) = {V:g} V. A load pulls the divider output down.","{V:g} V")
