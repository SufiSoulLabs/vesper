"""Makes the odds what they are supposed to be: python fighters/odds.py model.npz   writes odds.json, which pack.py puts into model.json.

Thousands of bouts between all kinds of cards, clumsy ones too, with random strength. From them a small net learns how much a card wins or loses by itself,
so that this can be taken away. What is left is the level a game asked for: 0 is a fair chance, a drunk is far below, a master above. Level is in log odds:
a difference of 1 wins 73%, 2 wins 88%, 3 wins 95%."""
import sys, json, pathlib, jax, jax.numpy as jnp, numpy as np, optax, ring as R, train as T
here = pathlib.Path(__file__).parent; N = 6144; SLIP = .4; DAY = .3
def fight(p, key, card, edge, slip):
    k2, k3 = jax.random.split(key); n = card.shape[0]; s = R.start(k2, n); s['card'], s['edge'] = card, edge * jnp.exp(DAY * jax.random.normal(jax.random.fold_in(key, 9), (n, 2)))   # good days and bad days
    def f(c, k):
        s, over, won = c; k1, k4 = jax.random.split(k); q = jax.random.categorical(k1, T.logits(p, R.look(s), R.can(s))); q = jnp.where(jax.random.uniform(k4, q.shape) < slip, R.WAIT, q)
        m, i = R.step(s, q); return (m, over | i['done'], jnp.where(i['done'] & ~over, i['won'][:, 0], won)), None
    return jax.lax.scan(f, (s, jnp.zeros(n, bool), jnp.zeros(n)), jax.random.split(k3, 452))[0][2]
fight = jax.jit(fight)
def draw(key, n):
    a, b, c, d = jax.random.split(key, 4); slip = jnp.where(jax.random.uniform(b, (n, 2)) < .6, 0, jax.random.uniform(c, (n, 2)) * SLIP); return R.cards(a, (n, 2))[0], slip, jnp.exp(.6 * jax.random.normal(d, (n, 2)))
def own(q, card, slip): return T.run(q, jnp.concatenate([card, slip[..., None] / SLIP], -1))[..., 0]
def edge_for(q, k, card, slip, level): return jnp.clip(jnp.exp((level - own(q, card, slip)) / k), .15, 6)
def main(name):
    d = np.load(name); p = [(jnp.array(d[f'w{i}']), jnp.array(d[f'b{i}'])) for i in range(3)]; key = jax.random.PRNGKey(1); data = []
    q, k = T.layers(key, [R.CARD + 1, 48, 1], .1), jnp.array(2.)
    opt = optax.adam(3e-3); loss = lambda P, c, s, e, y: (lambda l: optax.sigmoid_binary_cross_entropy(l, y).mean() + 1e-4 * sum((w ** 2).sum() for w, _ in P[0]))(own(P[0], c[:, 0], s[:, 0]) - own(P[0], c[:, 1], s[:, 1]) + P[1] * (jnp.log(e[:, 0]) - jnp.log(e[:, 1])))
    @jax.jit
    def fit(P, D, key):
        O = opt.init(P)
        def f(c, k): P, O = c; i = jax.random.randint(k, (2048,), 0, len(D[3])); g = jax.grad(loss)(P, *[x[i] for x in D]); u, O = opt.update(g, O, P); return (optax.apply_updates(P, u), O), None
        return jax.lax.scan(f, (P, O), jax.random.split(key, 1500))[0][0]
    P = (q, k)
    for r in range(8):   # later rounds make close fights with what was learned: those teach the most
        key, a, b, c = jax.random.split(key, 4); card, slip, e = draw(a, N)
        if r: e = edge_for(*P, card, slip, 0.) * e ** .5
        data.append((card, slip, e, (fight(p, b, card, e, slip) + 1) / 2)); P = fit(P, [jnp.concatenate(x) for x in zip(*data)], c)
    q, k = P; mid = own(q, R.BOOK, jnp.zeros(len(R.BOOK))).mean(); q[-1] = (q[-1][0], q[-1][1] - mid)
    print('strength counts', round(float(k), 2)); key, a, b = jax.random.split(key, 3); card, slip, _ = draw(a, N)
    for gap in (0, 1, 2, 3):
        lv = jnp.stack([jnp.full(N, gap / 2.), jnp.full(N, -gap / 2.)], 1); w = np.array((fight(p, b, card, edge_for(q, k, card, slip, lv), slip) + 1) / 2); print(f'asked {1 / (1 + np.exp(-gap)):.0%}, new cards won {w.mean():.0%}')
    (here / 'odds.json').write_text(json.dumps({'k': round(float(k), 4), 'slip': SLIP, 'day': DAY, 'net': [{'w': np.round(np.array(w), 4).tolist(), 'b': np.round(np.array(b), 4).tolist()} for w, b in q]}, separators=(',', ':')))
    e = np.array(edge_for(q, k, R.BOOK, jnp.zeros(len(R.BOOK)), 0.)); print('edges of the book from', e.min().round(2), 'to', e.max().round(2)); (here / 'edges.json').write_text(json.dumps({n: round(float(x), 3) for n, x in zip(json.loads((here / 'styles.json').read_text()), e)}, separators=(',', ':')))
if __name__ == '__main__': main(sys.argv[1])
