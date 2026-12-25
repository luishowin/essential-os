#!/usr/bin/env python3
"""Composes the Essential OS sounds. Nothing is sampled: every sound is computed here.

    python3 compose.py            all ten, into notifications/ and alarms/
    python3 compose.py dew relay  only these

Needs numpy, scipy and ffmpeg. The same script always gives the same sounds.

Five voices, each with a short sound and a long one:

    soft mallet     pebble   first-light
    glass           dew      lantern
    pulse, relay    dot      relay
    tines, wood     tine     courtyard
    warm synth      breath   climb

All ten are in D major, so two that overlap do not clash. The alarms are
rendered on a circle (what rings past the end is added to the start), so they
repeat without a seam.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, lfilter, resample_poly, sosfilt

SR = 48000
HERE = Path(__file__).resolve().parent
STEPS = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def hz(name):
    """'F#5' to 739.99"""
    semis = STEPS[name[0]] + name.count('#') + 12 * (int(name[-1]) + 1)
    return 440.0 * 2 ** ((semis - 69) / 12)


def clock(dur):
    return np.arange(int(dur * SR)) / SR


def fade(x, a=0.001, r=0.01):
    """Round both ends, so that nothing clicks."""
    na, nr = max(2, int(a * SR)), max(2, int(r * SR))
    x = x.copy()
    x[..., :na] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(na) / na)
    x[..., -nr:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)
    return x


def band(x, lo=None, hi=None, order=2):
    if lo:
        x = sosfilt(butter(order, lo, 'high', fs=SR, output='sos'), x)
    if hi:
        x = sosfilt(butter(order, hi, 'low', fs=SR, output='sos'), x)
    return x


# ---------- voices ----------

def modes(f, dur, table):
    """Struck things: partials that each die away at their own speed.
    table: (ratio, level, seconds to fall by 60 dB)"""
    t = clock(dur)
    out = np.zeros_like(t)
    for ratio, amp, t60 in table:
        if f * ratio < 16000:
            out += amp * np.sin(2 * np.pi * f * ratio * t) * np.exp(-6.91 * t / t60)
    return out


def thud(rng, dur, lo, hi, tau):
    t = clock(dur)
    return band(rng.standard_normal(t.size), lo, hi) * np.exp(-t / tau)


def pebble(f, vel, rng, dur=1.1):
    """A round, soft tap. The pitch rises into place, as a drop of water does."""
    t = clock(dur)
    slide = 1 - 0.09 * np.exp(-t / 0.011)
    ph = 2 * np.pi * np.cumsum(f * slide) / SR
    k = (660 / f) ** 0.5
    x = (np.sin(ph) * np.exp(-t / (0.16 * k))
         + 0.20 * vel * np.sin(2 * ph) * np.exp(-t / (0.07 * k))
         + 0.07 * vel * np.sin(3 * ph) * np.exp(-t / (0.035 * k)))
    x[:int(.06 * SR)] += 0.35 * vel * thud(rng, .06, 200, 1400, 0.008)
    return fade(x, 0.0025) * vel


def glass(f, vel, rng, dur=2.6, ring=1.0):
    """Thin glass. Left and right are a hair apart, which makes it shimmer."""
    k = ring * (1000 / f) ** 0.35
    sides = []
    for d in (-0.35, 0.35):
        x = modes(f + d, dur, [
            (1.0, 1.0, 1.9 * k), (2.002, 0.22 * vel, 1.2 * k), (2.756, 0.13 * vel, 0.7 * k),
            (4.07, 0.07 * vel, 0.4 * k), (5.404, 0.06 * vel ** 2, 0.22 * k)])
        x[:int(.02 * SR)] += 0.10 * vel * thud(rng, .02, 3000, 9000, 0.0025)
        sides.append(fade(x, 0.0012, 0.05))
    return np.array(sides) * vel


def tine(f, vel, rng, dur=1.6):
    """A thumb piano: a plucked metal tongue on a small wooden box."""
    k = (660 / f) ** 0.5
    x = modes(f, dur, [
        (1.0, 1.0, 1.15 * k), (2.0, 0.14, 0.6 * k), (3.01, 0.05 * vel, 0.3 * k),
        (5.42, 0.16 * vel, 0.16 * k), (6.27, 0.09 * vel, 0.11 * k)])
    x[:int(.05 * SR)] += 0.30 * vel * thud(rng, .05, 900, 3200, 0.005)
    x[:int(.12 * SR)] += 0.22 * modes(245, .12, [(1, 1, 0.09)])
    return fade(x, 0.001, 0.05) * vel


def wood(f, vel, rng, dur=1.3):
    """A marimba bar: the fourth and tenth partial, and a soft mallet."""
    k = (520 / f) ** 0.6
    x = modes(f, dur, [
        (1.0, 1.0, 0.85 * k), (3.98, 0.24 * vel, 0.20 * k), (9.8, 0.06 * vel ** 2, 0.06 * k)])
    x[:int(.04 * SR)] += 0.28 * vel * thud(rng, .04, 300, 2600, 0.006)
    return fade(x, 0.0015, 0.05) * vel


def blip(f, dur, duty=0.25, tilt=1.0):
    """A pulse wave without aliasing, stepped to 6 bits for a little grain."""
    t = clock(dur)
    x = np.zeros_like(t)
    for h in range(1, int(9000 / f) + 1):
        x += np.sin(np.pi * h * duty) / h ** tilt * np.cos(2 * np.pi * h * f * t)
    x /= np.abs(x).max()
    return fade(band(np.round(x * 32) / 32, None, 9500), 0.0008, 0.004)


def relay_click(rng, vel=1.0, pitch=1.0):
    """A small mechanical switch."""
    x = modes(1, .03, [(2350 * pitch, 1.0, .012), (3900 * pitch, 0.7, .008), (6100 * pitch, .45, .006)])
    x += 0.5 * thud(rng, .03, 1800, 9000, 0.0012)
    return fade(x, 0.0002, 0.005) * vel


def fm(f, vel, ratio=2.0, index=2.4, tau=0.12, dur=0.6):
    t = clock(dur)
    m = index * vel * np.exp(-t / (tau * 0.45)) * np.sin(2 * np.pi * f * ratio * t)
    return fade(np.sin(2 * np.pi * f * t + m) * np.exp(-t / tau), 0.001) * vel


def knock(vel=1.0):
    """A low knock that settles on D, with overtones that laptop speakers can carry."""
    t = clock(.22)
    ph = 2 * np.pi * np.cumsum(hz('D3') + 200 * np.exp(-t / 0.009)) / SR
    return fade(np.tanh(1.8 * np.sin(ph)) * np.exp(-t / 0.045), 0.001) * vel


def warm(f, dur, attack, release, bright=1.0, rng=None):
    """Three slightly detuned strings of partials. bright 0 to 1.5."""
    t = clock(dur + release)
    env = np.minimum(1, t / attack)
    env = env * env * (3 - 2 * env)
    env *= np.where(t > dur, np.exp(-(t - dur) / (release / 5)), 1)
    out = np.zeros((2, t.size))
    for cents, pan in ((-6, 0.2), (0, 0.5), (6, 0.8)):
        g = f * 2 ** (cents / 1200)
        x = np.zeros_like(t)
        for h in range(1, 12):
            if g * h > 9000:
                break
            # the higher partials arrive later and leave earlier, like a filter opening
            x += np.sin(2 * np.pi * g * h * t + rng.uniform(0, 6.28)) * env ** (1 + 0.35 * h) / h ** (2.7 - bright)
        out += np.array([x * np.cos(pan * np.pi / 2), x * np.sin(pan * np.pi / 2)])
    return fade(out, 0.002, 0.05) / 2.2


def pluck(f, vel, rng, bright=1.0, dur=0.7):
    """Warm synth, short: a saw whose upper partials die first."""
    t = clock(dur)
    sides = []
    for d in (-4, 4):
        g = f * 2 ** (d / 1200)
        x = np.zeros_like(t)
        for h in range(1, 14):
            if g * h > 10000:
                break
            x += np.sin(2 * np.pi * g * h * t) / h ** (1.9 - 0.5 * bright) * np.exp(-t * (5.5 + 5.0 * h / bright))
        sides.append(x)
    return fade(np.array(sides), 0.002, 0.03) * vel


# ---------- room, tape, master ----------

def room(seconds, seed, dark=1.0):
    """The echo of a room that does not exist: noise, dying faster the higher it is."""
    rng = np.random.default_rng(seed)
    n = int(SR * seconds * 1.4)
    t = np.arange(n) / SR
    out = np.zeros((2, n))
    edges = [220, 500, 1000, 2000, 4000, 8000]
    for i, (lo, hi) in enumerate(zip(edges[:-1], edges[1:])):
        t60 = seconds * (1 - 0.15 * i * dark)
        noise = band(rng.standard_normal((2, n)), lo, hi)
        out += noise * np.exp(-6.91 * t / t60) * 0.8 ** i
    out *= 1 - np.exp(-t / 0.006)
    out = np.pad(out, ((0, 0), (int(0.012 * SR), 0)))
    return out / np.sqrt((out ** 2).sum(axis=1, keepdims=True))


class Tape:
    """A stretch of time to put notes on. loop=True joins the end to the start."""

    def __init__(self, seconds, loop=False):
        self.n, self.loop = int(round(seconds * SR)), loop
        self.dry, self.wet = np.zeros((2, self.n)), np.zeros((2, self.n))

    def put(self, x, at, gain=1.0, pan=0.5, send=0.2):
        if x.ndim == 1:
            x = np.array([x * np.cos(pan * np.pi / 2), x * np.sin(pan * np.pi / 2)]) * 1.414
        i = int(round(at * SR))         # in a loop, never before 0: it would land at the end
        idx = np.arange(i, i + x.shape[1])
        if self.loop:
            idx %= self.n
        else:
            keep = (idx >= 0) & (idx < self.n)
            idx, x = idx[keep], x[:, keep]
        for c in (0, 1):
            np.add.at(self.dry[c], idx, x[c] * gain)
            np.add.at(self.wet[c], idx, x[c] * gain * send)

    def echo(self, delay, back=0.35, times=4, send=0.5):
        """Repeats that change sides. Only for loops."""
        src, d = self.dry.copy(), int(delay * SR)
        for k in range(1, times + 1):
            src = np.roll(src[::-1], d, axis=1) * back
            self.dry += src
            self.wet += src * send

    def mix(self, ir):
        size = self.n if self.loop else self.n + ir.shape[1]
        if ir.shape[1] > size:
            ir = ir[:, :size]
        wet = np.fft.irfft(np.fft.rfft(self.wet, size) * np.fft.rfft(ir, size), size)
        return self.dry + wet[:, :self.n]


def k_weight(x):
    """The ear's weighting from ITU-R BS.1770, at 48 kHz."""
    x = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285],
                [1, -1.69065929318241, 0.73248077421585], x)
    return lfilter([1, -2, 1], [1, -1.99004745483398, 0.99007225036621], x)


def loudness(x, short):
    """LUFS: the loudest 400 ms of a short sound, the gated average of a long one."""
    x = np.pad(x, ((0, 0), (SR // 2, SR // 2))) if short else x
    p = (k_weight(x) ** 2).sum(axis=0)
    c = np.cumsum(np.insert(p, 0, 0))
    w, hop = int(.4 * SR), int(.1 * SR)
    s = np.arange(0, p.size - w, hop // (10 if short else 1))
    z = (c[s + w] - c[s]) / w + 1e-12
    if short:
        return -0.691 + 10 * np.log10(z.max())
    z = z[-0.691 + 10 * np.log10(z) > -70]
    z = z[z > z.mean() * 0.1]
    return -0.691 + 10 * np.log10(z.mean())


def limit(x, ceiling):
    """Turns peaks down for a moment instead of cutting them off."""
    peak = np.abs(resample_poly(x, 4, 1, axis=1)).reshape(2, -1, 4).max(axis=(0, 2))
    need = np.minimum(1, ceiling / np.maximum(peak, 1e-9))
    w = int(.006 * SR) | 1
    hold = -maximum_filter1d(-need, w * 2 + 1)
    return x * uniform_filter1d(hold, w)


def master(x, target, short, ceiling=10 ** (-1.6 / 20)):
    n = x.shape[1]
    if not short:
        x = np.tile(x, 3)       # filters and limiter must also meet across the seam
    x = band(x, 110, 15000)
    part = (lambda y: y) if short else (lambda y: y[:, n:2 * n])
    for _ in range(3):
        x = x * 10 ** ((target - loudness(part(x), short)) / 20)
        x = limit(x, ceiling)
    x = part(x)
    return fade(x, 0.0005, 0.08) if short else x


# ---------- five short ones ----------

def n_pebble(rng):
    t = Tape(1.0)
    t.put(pebble(hz('E5'), .75, rng), .004, pan=.44, send=.10)
    t.put(pebble(hz('A5'), 1.0, rng), .124, pan=.56, send=.14)
    return t.mix(room(.5, 1))


def n_dew(rng):
    t = Tape(2.0)
    for at, note, vel, pan in ((.004, 'B5', .9, .4), (.052, 'F#6', .9, .5), (.108, 'C#7', .6, .6)):
        t.put(glass(hz(note), vel, rng, 1.9, ring=.75), at, send=.22)
    return t.mix(room(1.3, 2))


def n_dot(rng):
    t = Tape(.55)
    for at, note, dur in ((.004, 'A5', .026), (.082, 'A5', .026), (.160, 'E6', .062)):
        t.put(relay_click(rng, .55), at - .003, send=.05)
        t.put(blip(hz(note), dur), at, .55, send=.10)
    t.put(relay_click(rng, .4, .8), .300, pan=.6, send=.10)
    return t.mix(room(.22, 3))


def n_tine(rng):
    t = Tape(1.6)
    for at, note, vel, pan in ((.004, 'A5', .85, .42), (.112, 'E5', .75, .5), (.236, 'B5', 1.0, .58)):
        t.put(tine(hz(note), vel, rng), at, pan=pan, send=.12)
    return t.mix(room(.7, 4))


def n_breath(rng):
    t = Tape(1.7)
    for i, (note, g) in enumerate((('D5', .9), ('F#5', .6), ('A5', .8), ('E6', .55))):
        t.put(warm(hz(note), .20, .09 + .02 * i, 1.1, .9, rng), .004 + .018 * i, g, send=.25)
    air = clock(.7)
    puff = band(rng.standard_normal((2, air.size)), 1500, 5000) * np.sin(np.pi * np.minimum(1, air / .7) ** .6) ** 2
    t.put(puff, .0, .035, send=.3)
    t.put(pebble(hz('D5'), .5, rng, .5), .004, .5, send=.2)
    return t.mix(room(1.4, 5))


# ---------- five long ones ----------

def a_first_light(rng):
    """Eight slow bars. Wide chords, and a mallet that starts sparse and fills in."""
    beat = 60 / 72
    bar = 4 * beat
    t = Tape(8 * bar, loop=True)
    tune = [
        [(0, 'F#5'), (1.5, 'A5')],
        [(0, 'E5'), (1.5, 'F#5'), (3, 'A5')],
        [(0, 'D5'), (1.5, 'B5'), (2.5, 'A5')],
        [(0, 'F#5'), (1, 'A5'), (2, 'E5'), (3, 'F#5')],
        [(0, 'B5'), (1, 'A5'), (1.5, 'F#5'), (2.5, 'D5'), (3, 'F#5'), (3.5, 'A5')],
        [(0, 'D6'), (1, 'B5'), (1.5, 'A5'), (2.5, 'F#5'), (3, 'A5'), (3.5, 'B5')],
        [(0, 'E6'), (1, 'D6'), (1.5, 'B5'), (2, 'A5'), (3, 'B5'), (3.5, 'D6')],
        [(0, 'C#6'), (1, 'A5'), (2, 'E5')]]
    for b, notes in enumerate(tune):
        vel = min(1, .62 + .065 * b)
        for i, (at, note) in enumerate(notes):
            v = vel * (1 if at == int(at) else .82)
            t.put(pebble(hz(note), v, rng, 1.4), max(0, b * bar + at * beat + rng.normal(0, .003)), 1, .38 + .24 * (i % 2), .22)
    t.echo(beat * .75, .34, 3)
    chords = [('D4', 'A4', 'E5', 'F#5'), ('B3', 'F#4', 'A4', 'D5'), ('G3', 'D4', 'B4', 'F#5')]
    for c, notes in enumerate(chords):
        for note in notes:
            t.put(warm(hz(note), 2 * bar - .5, .5 + .3 * (c > 0), 2.2, .55 + .15 * c, rng), 2 * c * bar, .13 + .035 * c, send=.35)
    for b, notes in ((6, ('A3', 'E4', 'D5', 'E5')), (7, ('A3', 'E4', 'A4', 'C#5'))):
        for note in notes:
            t.put(warm(hz(note), (bar - .3) if b == 6 else 1.1, .35, 1.6, .9 if b == 6 else .6, rng), b * bar, .20 if b == 6 else .17, send=.35)
    for at, note in ((4, 'F#6'), (4.625, 'D6'), (5, 'A6'), (5.625, 'F#6'), (6, 'B6'), (6.5, 'A6')):
        t.put(glass(hz(note), .6, rng, 2.2), at * bar, .22, send=.5)
    return t.mix(room(2.4, 11))


def a_courtyard(rng):
    """Two players share one marimba and never strike together; a tune joins on top."""
    p = .150
    bar = 12 * p
    t = Tape(16 * bar, loop=True)
    first = ['A4 D5 F#5 A4 E5 D5', 'F#4 B4 D5 F#4 E5 D5', 'G4 B4 D5 G4 E5 D5', 'A4 C#5 E5 A4 E5 C#5']
    second = ['F#5 A5 - B5 A5 -', 'D5 F#5 - B5 F#5 -', 'D5 G5 - B5 A5 -', 'E5 A5 - B5 A5 -']
    bass = ['D4', 'B3', 'G3', 'A3']
    tune = {8: 'A5 D6 B5 A5', 9: 'F#5 B5 A5 -', 10: 'G5 B5 D6 E6', 11: 'E6 C#6 A5 -',
            12: 'F#6 E6 D6 B5', 13: 'D6 B5 F#5 A5', 14: 'B5 D6 E6 D6'}

    def strike(voice, note, at, vel, gain, pan, send=.13):
        if note != '-':
            t.put(voice(hz(note), min(1, vel * rng.uniform(.93, 1.04)), rng), max(0, at + rng.normal(0, .0025)), gain, pan, send)

    for b in range(15):
        c, s = b % 4, b * bar
        lift = .78 + .015 * b
        for i, note in enumerate(first[c].split()):
            strike(wood, note, s + 2 * i * p, lift * (1 if i % 3 == 0 else .8), .9, .36)
        if b >= 4:
            for i, note in enumerate(second[c].split()):
                strike(wood, note, s + (2 * i + 1) * p, lift * (.95 if i % 2 else .8), .72, .64)
        if b >= 2:
            strike(wood, bass[c], s, .9, .8, .5)
            strike(wood, bass[c], s + 7 * p, .7, .6, .5)
        for i, note in enumerate(tune.get(b, '').split()):
            strike(tine, note, s + 3 * i * p, 1, .85, .5, .2)
            if b >= 12:
                strike(wood, note, s + 3 * i * p, .8, .5, .5)
    for i, note in ((0, 'A5'), (1, 'E5'), (2, 'A5'), (3, 'D6')):
        strike(tine, note, 15 * bar + i * p, 1, .85, .5, .2)
        strike(wood, note, 15 * bar + i * p, .9, .7, .42)
    strike(wood, 'A3', 15 * bar, .9, .8, .5)
    strike(wood, 'D4', 15 * bar + 3 * p, .9, .6, .5)
    return t.mix(room(.9, 12))


def a_relay(rng):
    """Dot, grown into a pattern: switches, pulses and silence between them."""
    p = .120
    bar = 16 * p
    t = Tape(16 * bar, loop=True)
    call = [[(0, 'A5', 1), (1, 'A5', 1), (2, 'E6', 3)],
            [(0, 'A5', 1), (1, 'A5', 1), (2, 'E6', 3), (10, 'B5', 1), (11, 'D6', 2)],
            [(0, 'F#5', 1), (1, 'F#5', 1), (2, 'D6', 3)],
            [(0, 'G5', 1), (1, 'G5', 1), (2, 'D6', 3), (8, 'E6', 1), (10, 'C#6', 1), (12, 'A5', 2)]]
    answer = [(6, 'D5'), (7, 'A5'), (9, 'E5'), (12, 'F#5'), (14, 'A5')]
    roots = ['D5', 'D5', 'B4', 'G4']
    for b in range(16):
        s, last = b * bar, b == 15
        stop = 6 if last else 16
        for step in range(stop):
            hit = (step * 7) % 16 < 7
            if hit or (b >= 8 and step % 2 == 0):
                t.put(relay_click(rng, .62 if hit else .3, 1 if step % 4 else .82), s + step * p, .8, .3 + .4 * (step % 3) / 2, .07)
        for step, note, long in call[b % 4]:
            if step < stop:
                t.put(blip(hz(note), long * p * .42, .25 if b % 8 < 4 else .5), s + step * p, .66 if b < 4 else .50, .5, .12)
                if b >= 12:
                    t.put(blip(hz(note) / 2, long * p * .42, .5), s + step * p, .28, .5, .1)
        if b >= 4 and not last:
            shift = hz(roots[b % 4]) / hz('D5')
            for step, note in answer:
                near = min((hz(n) for n in ('D5', 'E5', 'F#5', 'G5', 'A5', 'B5', 'D6', 'B4', 'A4', 'G4')),
                           key=lambda f: abs(f - hz(note) * shift))
                t.put(fm(near, .85, 2, 2.2 + .12 * b), s + step * p, .55, .3 if step % 2 else .7, .16)
        if b >= 4:
            for step in (0, 6, 10) if not last else (0, 4):
                t.put(knock(.9), s + step * p, .55, .5, .04)
        if b % 4 == 3 and b > 4 and not last:
            for i in range(4):                      # a stutter into the next four bars
                t.put(blip(hz('A5') * (1, 1, 1.5, 2)[i], .02, .5), s + (14 + i / 2) * p, .4, .2 + .2 * i, .15)
    return t.mix(room(.35, 13))


def a_lantern(rng):
    """Glass, turning slowly in sixes. The tune comes in the second time round."""
    p = .200
    turn = 12 * p                                   # two bars of six for each chord
    t = Tape(12 * turn, loop=True)
    arps = ['D5 A5 E6 F#6 E6 A5', 'C#5 A5 C#6 E6 C#6 A5', 'B4 F#5 D6 F#6 D6 F#5', 'G4 D5 B5 F#6 D6 B5']
    pads = [('D4', 'A4', 'F#5'), ('C#4', 'A4', 'E5'), ('B3', 'F#4', 'D5'), ('G3', 'D4', 'B4')]
    tune = {4: [(0, 'F#6'), (6, 'E6'), (9, 'A6')], 5: [(0, 'E6'), (6, 'C#6')],
            6: [(0, 'D6'), (6, 'F#6'), (9, 'E6')], 7: [(0, 'D6'), (4, 'B5'), (8, 'D6')],
            8: [(0, 'A6'), (4, 'F#6'), (8, 'E6')], 9: [(0, 'E6'), (4, 'A6'), (8, 'C#6')],
            10: [(0, 'B6'), (4, 'A6'), (8, 'F#6')], 11: [(0, 'D6')]}
    for c in range(12):
        s, last = c * turn, c == 11
        notes = arps[c % 4].split()
        for i in range(12 if not last else 6):
            v = (.86 if i % 3 == 0 else .62) * (.85 + .015 * c)
            t.put(glass(hz(notes[i % 6]), v, rng, 1.8, ring=.62), max(0, s + i * p + rng.normal(0, .002)), .62, send=.2)
        for i, note in tune.get(c, []):
            t.put(glass(hz(note), 1, rng, 2.4, ring=.9), s + i * p, .72, send=.3)
            t.put(glass(hz(note) / 2, .8, rng, 2.0, ring=.8), s + i * p + .004, .42, send=.2)
        if c >= 2:
            for note in pads[c % 4]:
                t.put(warm(hz(note), turn - .4 if not last else .7, .4, 1.4, .6, rng), s, .10 + .008 * c, send=.3)
    return t.mix(room(1.8, 14))


def a_climb(rng):
    """The firm one. Groups of three that step upwards, for people who sleep through the rest."""
    p = 60 / 132 / 4
    bar = 16 * p
    t = Tape(16 * bar, loop=True)
    steps = ['D5 D5 F#5 D5 F#5 A5', 'E5 E5 A5 E5 A5 B5', 'F#5 F#5 B5 F#5 B5 D6', 'G5 G5 B5 G5 B5 D6',
             'A5 A5 D6 A5 D6 E6', 'A5 A5 C#6 A5 C#6 E6', 'B5 B5 D6 B5 D6 F#6', 'C#6 C#6 E6 C#6 E6 A6']
    chords = [('D4', 'A4'), ('A3', 'E4'), ('B3', 'F#4'), ('G3', 'D4'), ('D4', 'A4'), ('A3', 'E4'), ('B3', 'F#4'), ('A3', 'E4')]
    for b in range(15):
        s, k = b * bar, b % 8
        bright = .75 + .04 * b
        for step, note in zip((0, 2, 4, 8, 10, 12), steps[k].split()):
            accent = 1 if step in (0, 4, 8, 12) else .82
            t.put(pluck(hz(note), accent, rng, bright), s + step * p, .62, send=.16)
            if b >= 8:
                t.put(pluck(hz(note) / 2, accent * .8, rng, bright), s + step * p, .42, send=.1)
        for note in chords[k]:
            t.put(warm(hz(note), bar * .8, .12, .5, .8, rng), s, .12 + .006 * b, send=.25)
        if b >= 4:
            for step in (0, 4, 8, 12):
                t.put(knock(.9), s + step * p, .5, send=.04)
        if b >= 8:
            for step in range(2, 16, 4):
                t.put(thud(rng, .09, 4500, 10000, .016), s + step * p, .16, .42 + .16 * (step % 8 == 2), .1)
    s = 15 * bar
    for step, notes in ((0, ('A5', 'E6')), (2, ('A5', 'E6')), (4, ('D5', 'A5', 'F#6'))):
        for note in notes:
            t.put(pluck(hz(note), .9, rng, 1.2, 1.0), s + step * p, .55, send=.25)
        t.put(knock(.9), s + step * p, .5, send=.04)
    return t.mix(room(1.0, 15))


SOUNDS = {
    # name: (composer, folder, loudness in LUFS, seed)
    'pebble': (n_pebble, 'notifications', -20, 101), 'dew': (n_dew, 'notifications', -20, 102),
    'dot': (n_dot, 'notifications', -20, 103), 'tine': (n_tine, 'notifications', -20, 104),
    'breath': (n_breath, 'notifications', -20, 105),
    'first-light': (a_first_light, 'alarms', -18, 201), 'lantern': (a_lantern, 'alarms', -17, 202),
    'relay': (a_relay, 'alarms', -16, 203), 'courtyard': (a_courtyard, 'alarms', -16, 204),
    'climb': (a_climb, 'alarms', -15, 205),
}


def write(name, wav_dir=None):
    compose, folder, target, seed = SOUNDS[name]
    x = master(compose(np.random.default_rng(seed)), target, folder == 'notifications')
    out = HERE / folder / f'{name}.oga'
    out.parent.mkdir(exist_ok=True)
    raw = x.T.astype('<f4').tobytes()
    head = ['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-']
    title = name.replace('-', ' ').title()
    subprocess.run(head + ['-c:a', 'libvorbis', '-q:a', '6', '-fflags', '+bitexact', '-metadata', f'title={title}',
                           '-metadata', 'album=Essential OS sounds', '-f', 'ogg', str(out)], input=raw, check=True)
    if wav_dir:
        subprocess.run(head + ['-c:a', 'pcm_f32le', f'{wav_dir}/{name}.wav'], input=raw, check=True)
    print(f'{folder}/{name}.oga  {x.shape[1] / SR:.2f} s  {out.stat().st_size // 1024} KB')


if __name__ == '__main__':
    args = sys.argv[1:]
    wavs = args.pop(0)[6:] if args and args[0].startswith('--wav=') else None
    for name in args or SOUNDS:
        write(name, wavs)
