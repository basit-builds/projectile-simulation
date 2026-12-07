# Projectile Motion: With vs Without Air Resistance

A Python simulation that shows how air resistance changes the flight of a thrown ball.

![Results graph](projectile_results.png)

## The question

How much does air resistance shorten a ball's flight, and which launch angle throws it the farthest?

## How it works

The program moves the ball forward in tiny time steps (0.001 s), like the frames of a cartoon. In each step it:

1. Works out the forces: gravity pulls down, and drag pushes against the motion.
2. Updates the ball's speed.
3. Updates the ball's position.
4. Repeats until the ball hits the ground.

Drag force = ½ × air density × drag coefficient × area × speed²

Settings: a 0.145 kg ball with a 3.7 cm radius, launched at 30 m/s.

## Results

| Case | Distance |
|---|---|
| 45°, no air resistance | 91.7 m |
| 45°, with air resistance | 59.3 m |
| Best angle with air resistance (42°) | 59.6 m |

Air resistance cuts the distance by about a third. The best angle also drops below 45°, because a lower throw spends less time in the air fighting drag.

## What I learned

- How to turn physics equations into a step-by-step computer simulation.
- Why real-world results differ from the "ideal" textbook answer.
- How to plot and compare results with Matplotlib.

## How to run it

```
pip install matplotlib
python projectile_with_air_resistance.py
```

Try changing `launch_speed`, `ball_radius` or `air_density` at the top of the file and see what happens.

## Next steps

- Add wind (headwind and tailwind) to see how it changes the best angle.
- Compare different balls, such as a football and a table tennis ball.
- Test the simulation against real throws measured with a tape measure.

Made by Abdul Basit Aamir as part of my mechanical engineering project portfolio.

- Idea: model wind as an extra force pushing against the ball's horizontal motion.
