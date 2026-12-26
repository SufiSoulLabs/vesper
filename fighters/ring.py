"""The training ground: thousands of fights at once, with reach, height and speed from recorded people (moves.json).
fighter.js holds the same rules for games. check.mjs proves that the two agree: change one, change the other."""
import json, pathlib, jax, jax.numpy as jnp, numpy as np
M = json.loads((pathlib.Path(__file__).parent / 'moves.json').read_text()); NAMES = [n for n in M if n not in ('block', 'duck')]; K = len(NAMES)
col = lambda k: jnp.array([M[n].get(k, 0) for n in NAMES], jnp.float32)
REACH, HEIGHT, SPEED, REC = col('reach'), col('height'), col('speed'), col('recover')
TELL = .12 + col('windup'); LEG = jnp.array([M[n]['limb'].startswith('foot') for n in NAMES], jnp.float32)
DMG = 2 + .7 * SPEED * (.8 + .2 * LEG); COST = 5 + 1.5 * SPEED; GRAB, DOWN_S, HOLD_S, FLOOR, LOCK, HIPS = jnp.array([M[n]['limb'] == 'grab' for n in NAMES]), col('down'), col('hold'), col('floor') > 0, col('lock') > 0, col('hips') > 0; TAP = 18;     # floor: only on somebody who is down. lock: he gives up at TAP. hips: a sprawl stops it
DMG, COST = jnp.where(col('dmg') > 0, col('dmg'), DMG), jnp.where(col('dmg') > 0, col('cost'), COST); LOW, HIGH = HEIGHT < 1.0, HEIGHT >= 1.45; BOOT = jnp.array([n in ('boot', 'push') for n in NAMES])
KIND = jnp.stack([REACH, HEIGHT / 1.8, SPEED / 10, TELL * 2, LOW * 1., HIGH * 1., GRAB * 1., FLOOR * 1., LOCK * 1., HIPS * 1.], 1); KINDS = KIND.shape[1]
WAIT, IN, OUT, BLOCK, DUCK, PULL, SHIN, SPRAWL, HITS = 0, 1, 2, 3, 4, 5, 6, 7, 8; ACTS = HITS + K
FREE, WIND, REST, STUN, GUARD, UNDER, RAISED, BACK, DOWN, HOLD, HELD = range(11); DT = .1; WALL = 3.; LATE = 2          # sees the other one 0.2 s late, as a person does
# A card: aggression distance combos counter guard trick (0..1), temper (-1..1), weight size (-1..1), then a 1 for each favourite blow
TRAITS = 'aggression distance combos counter guard trick temper weight size'.split(); CARD = 9 + K; NEMA = 7; PHASES = 11; OBS = 2 * (PHASES + KINDS) + 6 + 3 + NEMA + 7 + NEMA + CARD + 1

_e = pathlib.Path(__file__).parent / 'edges.json'; _e = json.loads(_e.read_text()) if _e.exists() else {}; EDGE = jnp.array([_e.get(n, 1.) for n in json.loads((pathlib.Path(__file__).parent / 'styles.json').read_text())], jnp.float32)
BOOK = jnp.array([[s[t] for t in TRAITS] + [float(n in s['favourites']) for n in NAMES] for s in json.loads((pathlib.Path(__file__).parent / 'styles.json').read_text()).values()], jnp.float32)
def cards(key, shape):
    """Six of ten fighters come from the style book, each a little different from its teacher; the others are nobody's style, so that the model can also fight like a card it never met"""
    a, b, c, d = jax.random.split(key, 4); who = jax.random.randint(a, shape, 0, len(BOOK)); s = BOOK[who]; t = s[..., :9] + .1 * jax.random.normal(b, (*shape, 9)); s = jnp.concatenate([jnp.clip(t[..., :6], 0, 1), jnp.clip(t[..., 6:], -1, 1), s[..., 9:]], -1)
    u = jax.random.uniform(c, (*shape, 1)) < .6; return jnp.where(u, s, strangers(d, shape)), jnp.where(u[..., 0], EDGE[who], 1.)
def strangers(key, shape):
    a, b, c, d = jax.random.split(key, 4); r = jax.random.beta(a, .8, .8, (*shape, 6)); t = jax.random.uniform(b, (*shape, 3), minval=-1, maxval=1)
    rank = jnp.argsort(jnp.argsort(jax.random.uniform(c, (*shape, K)), -1), -1); return jnp.concatenate([r, t, (rank < 3) * 1.], -1)
def body(c): w, s = c[..., 7], c[..., 8]; return dict(quick=1 - .15 * w - .05 * s, power=1 + .11 * w, tough=1 + .06 * w, size=1 + .1 * s)
def wants(c, hp):
    """What this card asks for right now: blows a second, distance, share of blows in chains, of answers, of blocks among defences, of feints, of favourites"""
    hurt = (hp < 40) * c[..., 6]; return jnp.stack([(.15 + .85 * c[..., 0]) * (1 + .8 * hurt), .6 + 1.2 * c[..., 1] - .4 * hurt, .75 * c[..., 2], .1 + .7 * c[..., 3], c[..., 4], .4 * c[..., 5], jnp.full(hp.shape, .7)], -1)
def seen(s): return jnp.concatenate([jax.nn.one_hot(s['phase'], PHASES), KIND[s['move']] * (s['phase'] == WIND)[..., None] ], -1)
def start(key, n):
    k1, k2 = jax.random.split(key); z = jnp.zeros((n, 2)); g = jax.random.uniform(k2, (n, 1), minval=.7, maxval=1.5); c, e = cards(k1, (n, 2)); zi = z.astype(int)
    s = dict(x=jnp.concatenate([-g, g], 1), phase=zi, timer=z, move=zi, hp=z + 100, stam=z + 100, since=z + 2, danger=z + 2, card=c, edge=e, bluff=z + 2, grip=z, use=jnp.full((n, 2, K), .18), sly=z > 1, ans=z > 1, t=z[:, 0])
    s['ema'] = jnp.stack([z + .5, z + 1.2, z + .35, z + .4, z + .5, z + .2, z + .5], -1); s['late'] = jnp.stack([seen(s)] * LATE); return s
flip = lambda a: a[:, ::-1]
def look(s):
    """Everything a fighter knows"""
    gap = (s['x'][:, 1] - s['x'][:, 0])[:, None] * jnp.ones((1, 2)); room = jnp.stack([s['x'][:, 0] + WALL, WALL - s['x'][:, 1]], 1); late = flip(s['late'][0]); w = wants(s['card'], s['hp']); c = lambda a: jnp.clip(a, 0, 2)
    return jnp.concatenate([jax.nn.one_hot(s['phase'], PHASES), KIND[s['move']] * (s['phase'] == WIND)[..., None], late,
        jnp.stack([s['hp'] / 100, s['stam'] / 100, flip(s['hp']) / 100, flip(s['stam']) / 100, room / 3, flip(room) / 3], -1),
        jnp.stack([gap, s['timer'] * 2, c(s['since'])], -1), s['ema'], w, flip(s['ema']), s['card'], c(s['danger'])[..., None]], -1)
def can(s):
    f = s['phase'] == FREE; w = (s['phase'] == WIND) & (s['timer'] > DT * 1.5)
    struggle = (s['phase'] == HELD) & (s['stam'] >= 2); floor = (flip(s['phase']) == DOWN)[..., None] | ~FLOOR     # a pin or a lock on the ground needs somebody on the ground; who is held can struggle: OUT
    return jnp.concatenate([jnp.stack([f | True, f, f | struggle, f, f, w, f, f], -1), f[..., None] & (s['stam'][..., None] >= COST) & floor], -1)
def step(s, a):
    s = dict(s); b = body(s['card']); free = s['phase'] == FREE; hit = free & (a >= HITS); m = jnp.where(hit, a - HITS, s['move']); pull = (s['phase'] == WIND) & (a == PULL); sgn = jnp.array([1., -1.])
    blk, dck = free & (a == BLOCK), free & (a == DUCK); shn, spr = free & (a == SHIN), free & (a == SPRAWL); was = flip(s['phase'])
    go = jnp.where(free & (a == IN), 1.6, 0) - jnp.where(free & (a == OUT), 1.3, 0); x = s['x'] + sgn * go * b['quick'] * DT
    ph = jnp.where(hit, WIND, jnp.where(pull, REST, jnp.where(blk, GUARD, jnp.where(dck, UNDER, jnp.where(shn, RAISED, jnp.where(spr, BACK, s['phase']))))))
    t = jnp.where(hit, TELL[m] / b['quick'], jnp.where(pull, .15, jnp.where(blk | shn, .3, jnp.where(dck | spr, .35, s['timer'])))) - DT; pry = (s['phase'] == HELD) & (a == OUT) & (s['stam'] >= 2); t = t - .1 * (pry | flip(pry)); squeeze = jnp.where(s['phase'] == HOLD, s['grip'] * DT, 0)
    st = s['stam'] - jnp.where(hit, COST[m], 0) - jnp.where(dck | spr, 3, 0) - jnp.where(pry, 2, 0) + jnp.where(pull, .7 * COST[m], 0)
    # a fake opens the other one for the next blow; an answer to a miss hits harder; tired blows are weak
    chain = s['since'] < .35; answer = (was == REST) | (s['danger'] < .55); sly = jnp.where(hit, s['bluff'] < .75, s['sly']); ans = jnp.where(hit, answer, s['ans'])
    over = (t <= 1e-4) & (ph != FREE); land = over & (ph == WIND); ph = jnp.where(land, REST, jnp.where(over, FREE, ph)); t = jnp.where(land, REC[m] / b['quick'], jnp.where(over, 0, t))
    gap = (x[:, 1] - x[:, 0])[:, None]; far = REACH[m] * b['size']; op = flip(ph); g = GRAB[m]; near = land & (gap <= far + .28) & (g | (gap >= .5 * far)) & ((op == DOWN) == FLOOR[m])
    stopped = near & (op == GUARD) & ~LOW[m] & ~g & ~sly | near & (op == RAISED) & LOW[m] & LEG[m].astype(bool) & ~sly; under = near & (op == UNDER) & HIGH[m] & ~sly | near & (op == BACK) & HIPS[m]; clean = near & ~stopped & ~under; clean = clean & ~(g & flip(clean))     # a grab goes through a block; a blow that lands at the same moment breaks it, and two grabs break each other
    d = DMG[m] * s['edge'] * b['power'] / flip(b['tough']) * jnp.where(op == REST, 1.4, 1) * jnp.where(sly, 1.3, 1) * jnp.where(ans, 1.3, 1) * (.6 + .4 * jnp.clip(st / 50, 0, 1)) * jnp.where((op == UNDER) & ~HIGH[m] | (op == BACK), 1.25, 1); holds = clean & (HOLD_S[m] > 0); throws = clean & (DOWN_S[m] > 0); dealt = jnp.where(clean & ~holds, d, 0) + jnp.where(stopped, .15 * d, 0) + squeeze
    t = t + jnp.where(land & ~clean, .1, 0); got, gd = flip(clean), flip(d); ph = jnp.where(got, STUN, ph); t = jnp.where(got, .25 + .015 * gd, t); om = flip(m); thrown, held = flip(throws), flip(holds)
    ph = jnp.where(thrown, DOWN, jnp.where(held, HELD, jnp.where(holds, HOLD, ph))); t = jnp.where(thrown, DOWN_S[om], jnp.where(held, HOLD_S[om], jnp.where(holds, HOLD_S[m], t))); grip = jnp.where(holds, d / jnp.where(holds, HOLD_S[m], 1), s['grip'])
    push = jnp.where(got, jnp.where(thrown, .3, jnp.where(held, (.5 - gap) / 2, jnp.where(BOOT[om], .6, .12 + .01 * gd))), jnp.where(flip(stopped), .1, jnp.where(holds, (.5 - gap) / 2, 0))); x = jnp.clip(x - sgn * push, -WALL, WALL)
    lack = jnp.maximum(0, .45 - (x[:, 1] - x[:, 0])) / 2; mid = jnp.clip((x[:, 0] + x[:, 1]) / 2, -WALL + .225, WALL - .225); x = jnp.where((lack > 0)[:, None], jnp.stack([mid - .225, mid + .225], 1), x)
    st = jnp.clip(st - jnp.where(flip(stopped), 4 + .8 * gd, 0) + jnp.where(ph == FREE, 9, 4) * DT, 0, 100); hp = jnp.maximum(0, s['hp'] - flip(dealt)); tap = (s['phase'] == HOLD) & LOCK[s['move']] & (flip(hp) <= TAP); hp = jnp.where(flip(tap), 0, hp)
    # habits, remembered with fading
    e = s['ema']; fav = jnp.take_along_axis(s['card'][..., 9:], m[..., None], -1)[..., 0]; mix = lambda i, on, v, r: jnp.where(on, e[..., i] * (1 - r) + v * r, e[..., i])
    r = DT / 4; ended = land | pull
    e = jnp.stack([e[..., 0] * (1 - r) + hit * r / DT, e[..., 1] * (1 - DT / 3) + (x[:, 1] - x[:, 0])[:, None] * DT / 3, mix(2, hit, chain, .15), mix(3, hit, answer, .15), mix(4, blk | dck | shn | spr, blk | shn, .2), mix(5, ended, pull, .15), mix(6, hit, fav, .15)], -1); apart = ((ph >= DOWN).any(1) | (s['phase'] >= DOWN).any(1))[:, None, None] & (jnp.arange(NEMA) < 2); e = jnp.where(apart, s['ema'], e)     # on the ground nobody can keep a rhythm or a distance
    since = jnp.where(ph == WIND, 0, jnp.where((s['phase'] == WIND) | (ph == REST) | (ph == HOLD), 0, s['since'] + DT)); danger = jnp.where(flip(land), 0, s['danger'] + DT)
    n = dict(x=x, phase=ph, timer=jnp.where(ph == FREE, 0, t), move=m, hp=hp, stam=st, since=since, danger=danger, card=s['card'], edge=s['edge'], bluff=jnp.where(pull, 0, s['bluff'] + DT), sly=sly, ans=ans, grip=grip, use=jnp.where(hit[..., None], s['use'] * .9 + .1 * jax.nn.one_hot(m, K), s['use']), t=s['t'] + DT, ema=e); n['late'] = jnp.concatenate([s['late'][1:], seen(n)[None]])
    done = (hp <= 0).any(1) | (n['t'] > 45); lead = (hp - flip(hp)); won = jnp.where(done[:, None], jnp.sign(lead), 0)
    scale = jnp.array([1., 1., 2., 2., .6, 2., 1.]); off = (jnp.minimum(jnp.abs(e - wants(s['card'], hp)), 1) * scale)
    return n, dict(done=done, won=won, dealt=dealt, off=off, hit=hit, clean=clean, stopped=stopped, under=under, pull=pull, blk=blk | shn, dck=dck | spr, shn=shn, spr=spr, tap=tap, chain=hit & chain, answer=hit & answer, land=land, throws=throws, holds=holds, proud=clean * g * fav, unused=(s['card'][..., 9:] * jnp.maximum(0, .18 - n['use'])).sum(-1) / .54, fav=hit * fav)
