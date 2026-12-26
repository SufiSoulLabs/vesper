"""The test that the model is complete: python fighters/master.py model.npz [small]   (after odds.py)
One fighter who holds every style of the book and may change it every 1.5 s. He has an average body and no extra strength: in every style he hits as hard as is fair for that style.
Which style suits the moment he learns from bouts, seeing only what any fighter sees, never the other one's card. Then three checks:
1. he is ahead of the single styles  2. he used many of them  3. he gets worse when a family of styles is taken away (what does not hurt him adds nothing yet)"""
import sys, json, pathlib, jax, jax.numpy as jnp, numpy as np, optax, ring as R, train as T, odds as O
here = pathlib.Path(__file__).parent; NAMES = list(json.loads((here / 'styles.json').read_text())); EVERY, STEPS = 15, 450; SMALL = len(sys.argv) > 2; N = 512 if SMALL else 3072
B = R.BOOK.at[:, 7:9].set(0.); n = len(B); o = json.loads((here / 'odds.json').read_text()) if (here / 'odds.json').exists() else None
own = lambda c: O.own([(jnp.array(l['w']), jnp.array(l['b'])) for l in o['net']], c, jnp.zeros(c.shape[:-1])); fair = lambda c: jnp.clip(jnp.exp(-own(c) / o['k']), .15, 6) if o else jnp.ones(c.shape[:-1]); EDGE, THEIRS = fair(B), fair(R.BOOK)
SEES = jnp.array([i for i in range(R.OBS) if not (R.OBS - 1 - R.CARD <= i < R.OBS - 1) and not (0 <= i - (2 * (R.PHASES + R.KINDS) + 9 + R.NEMA) < 7)])     # everything but his own card and what it asks for
G = [i for i, x in enumerate(R.NAMES) if bool(R.GRAB[i])]; share = lambda I: np.array(B[:, 9 + np.array(I)].sum(1)); LK = [i for i in G if bool(R.LOCK[i] | (R.HOLD_S[i] > 0))]; KICK = [i for i in range(R.K) if bool(R.LEG[i])]; TH = [i for i in G if i not in LK]; HAND = [i for i in range(R.K) if i not in G + KICK]
FAMILY = {'hands, elbows, knees': share(HAND) >= 2, 'kicks': share(KICK) >= 2, 'throws': share(TH) >= 1, 'holds, chokes, locks': share(LK) >= 1, 'patient': np.array(B[:, 3]) > .6, 'pressing': np.array(B[:, 0]) > .7}
def value(q, f): h = T.run(q[0], f); g = T.run(q[1], B); return h[:, :-1] @ g[:, :-1].T + h[:, -1:] + g[:, -1]     # how good is each style right now
def bouts(p, q, key, may, heat, one):
    """may: the styles he is allowed. heat: how much he still tries things out. one: he is this single style all the time (-1: the master)"""
    k1, k2, k3 = jax.random.split(key, 3); s = R.start(k1, N); foe = jax.random.randint(k2, (N,), 0, n); day = jnp.exp(O.DAY * jax.random.normal(jax.random.fold_in(key, 9), (N, 2)))
    def leg(c, k):
        s, over, won = c; a, b = jax.random.split(k); f = R.look(s)[:, 0][:, SEES]; pick = jax.random.categorical(a, jnp.where(may, value(q, f) / heat, -1e9)); pick = jnp.where(one >= 0, one, pick); s = dict(s, card=jnp.stack([B[pick], R.BOOK[foe]], 1), edge=jnp.stack([EDGE[pick], THEIRS[foe]], 1) * day); was = over
        def f1(c, k): s, over, won = c; m, i = R.step(s, jax.random.categorical(k, T.logits(p, R.look(s), R.can(s)))); return (m, over | i['done'], jnp.where(i['done'] & ~over, i['won'][:, 0], won)), None
        c, _ = jax.lax.scan(f1, (s, over, won), jax.random.split(b, EVERY)); return c, (f, pick, ~was)
    (s, over, won), (f, pick, live) = jax.lax.scan(leg, (s, jnp.zeros(N, bool), jnp.zeros(N)), jax.random.split(k3, STEPS // EVERY)); y = jnp.where(over, (won + 1) / 2, jnp.where(s['hp'][:, 0] > s['hp'][:, 1], 1., 0.)); return f, pick, live, y, foe
bouts = jax.jit(bouts)
def main(name):
    p = T.load(np.load(name)); key = jax.random.PRNGKey(2); a, b, key = jax.random.split(key, 3); q = (T.layers(a, [len(SEES), 64, 33], .1), T.layers(b, [R.CARD, 64, 33], .1)); opt = optax.adam(2e-3); every = jnp.ones(n, bool); data = []
    def loss(q, f, c, y, w): return (w * optax.sigmoid_binary_cross_entropy(jnp.take_along_axis(value(q, f), c[:, None], 1)[:, 0], y)).sum() / w.sum() + 1e-4 * sum((x[0] ** 2).sum() for l in q for x in l)
    @jax.jit
    def fit(q, D, key):
        def f(c, k): q, S = c; i = jax.random.randint(k, (2048,), 0, len(D[2])); g = jax.grad(loss)(q, *[x[i] for x in D]); u, S = opt.update(g, S, q); return (optax.apply_updates(q, u), S), None
        return jax.lax.scan(f, (q, opt.init(q)), jax.random.split(key, 200 if SMALL else 1500))[0][0]
    for r in range(2 if SMALL else 6):
        key, a, b = jax.random.split(key, 3); f, c, live, y, _ = bouts(p, q, a, every, 1e3 if r == 0 else .25, -1); data.append((f.reshape(-1, f.shape[-1]), c.reshape(-1), jnp.tile(y, len(c)), live.reshape(-1) * 1.)); print(f'round {r}: wins {float(y.mean()):.1%}', flush=True); q = fit(q, [jnp.concatenate(x) for x in zip(*data)], b)
    def judge(may, one=-1, seed=77, times=1 if SMALL else 3):
        w, P = [], []
        for t in range(times): _, c, live, y, _ = bouts(p, q, jax.random.PRNGKey(seed + t), may, .02, one); w.append(float(y.mean())); P.append(np.array(c)[np.array(live)])
        return np.mean(w), np.concatenate(P)
    err = .5 / np.sqrt(N * (1 if SMALL else 3)); m, used = judge(every); u = np.bincount(used, minlength=n) / len(used); top = np.argsort(-u)
    print(f'1. the master wins {m:.1%} against every style of the book (give or take {2 * err:.1%}); even is 50%'); eff = np.exp(-(u[u > 0] * np.log(u[u > 0])).sum())
    best = [(judge(every, i, 77, 1)[0], NAMES[i]) for i in top[:3]]; print('   his three favourite styles alone, by the same average body:', ', '.join(f'{x} {w:.0%}' for w, x in best))
    print(f'2. he used {(u > .001).sum()} styles, as many as {eff:.0f} used equally; most:', ', '.join(f'{NAMES[i]} {u[i]:.0%}' for i in top[:8]))
    for k, on in FAMILY.items(): w, _ = judge(jnp.array(~on)); print(f'3. without {k} ({on.sum()} styles, {u[on].sum():.0%} of his time): {w:.1%}, {(w - m) * 100:+.1f} points')
if __name__ == '__main__': main(sys.argv[1])
