"""what the lettering needs: words stand in front of the lens (same fixed board for the whole film), plus flashes and whips."""
import numpy as np
def S(a, b, x): x = np.clip((x-a)/(b-a), 0, 1); return x*x*(3-2*x)
def camera(T): return np.zeros(3), np.eye(3), 40.
def off(T): return np.zeros(3)
WHIP = ((33.80, 34.20), (35.92, 36.32)); FLASH = (37.90, 38.70, 39.42, 41.12, 50.62)
def whip(T):
    for a, b in WHIP:
        if a < T < b: u = (T-a)/(b-a); return 30*u*u*(1-u)*(1-u)/1.875
    return 0.
def flash(T): return max([0.]+[float(np.exp(-(T-t)/.07)) for t in FLASH if 0 <= T-t < .4]+[.55*float(S(t-.07, t, T)) for t in FLASH if -.07 < T-t < 0])
