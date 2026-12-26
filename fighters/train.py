"""Teaches one model to fight in any style: python fighters/train.py OUT.npz [rounds] [START.npz]. Needs jax and optax (pip, free, no graphics card).
Two copies with different cards fight each other. Each is paid for winning and for moving the way its card says. A quarter of the fights are against simple stand-ins for bad habits of human players, a quarter against older selves.
Before a lopsided fight is forgotten, the same two meet again half the time. Landing a throw or hold that is its own favourite pays a little extra (PRIDE): without it wrestlers learn to box, which is easier to learn.
Leaving one of its three favourites unused costs a little (VARY): without it each fighter has one move.
The edges (balance.py) and a good or bad day (FORM) are on, unseen."""
import sys, time, functools, jax, jax.numpy as jnp, numpy as np, optax, ring as R
N, T, EPOCHS, PARTS, GAMMA, LAM, FORM, PRIDE, VARY, STYLE = 1024, 64, 3, 8, .98, .95, .2, .25, .15, float(__import__("os").environ.get("STYLE", .2))
def layers(key, sizes, last): ks = jax.random.split(key, len(sizes)); return [(jax.nn.initializers.orthogonal(last if i == len(sizes) - 2 else 1.4)(ks[i], (a, b)), jnp.zeros(b)) for i, (a, b) in enumerate(zip(sizes, sizes[1:]))]
def run(p, x):
    for w, b in p[:-1]: x = jnp.tanh(x @ w + b)
    return x @ p[-1][0] + p[-1][1]
def load(d, pre=''): return [tuple(jnp.array(d[f'{pre}{x}{i}']) for x in 'wbf' if f'{pre}{x}{i}' in d) for i in range(3)]
def logits(p, o, ok):
    """f: each move's own pull when it is a favourite, straight from the card. So a new move is used from the first day by the styles that love it"""
    l = run(p, o); return jnp.where(ok, l.at[..., R.HITS:].add(p[-1][2] * o[..., -1 - R.K:-1]) if len(p[-1]) > 2 else l, -1e9)
def bots(key, s, kind, pet):
    """0 one blow over and over, 1 blocks and pokes, 2 runs and strikes back, 3 presses anything, 4 only grabs"""
    k1, k2, k3 = jax.random.split(key, 3); n = kind.shape[0]; u = jax.random.uniform(k1, (n,)); any_ = R.HITS + jax.random.randint(k2, (n,), 0, R.K); gap = s['x'][:, 1] - s['x'][:, 0]; pet = R.HITS + pet; far = gap > R.REACH[pet - R.HITS] + .2
    grab = R.HITS + jnp.array([R.NAMES.index(x) for x in ('tackle', 'throw', 'clinch', 'pin')])[jnp.where(s['phase'][:, 0] == R.DOWN, 3, any_ % 3)]
    a = jnp.select([kind == 4, kind == 0, kind == 1, kind == 2], [jnp.where(gap > .85, R.IN, jnp.where(u < .5, grab, R.WAIT)), jnp.where(far, R.IN, jnp.where(u < .5, pet, R.WAIT)), jnp.where(u < .75, R.BLOCK, jnp.where(far, R.IN, pet)), jnp.where(gap < 1.1, jnp.where(u < .25, any_, R.OUT), R.WAIT)], jnp.where(u < .4, any_, jax.random.randint(k3, (n,), 0, 5)))
    ok = jnp.take_along_axis(R.can(s)[:, 1], a[:, None], 1)[:, 0]; return jnp.where(ok, a, R.WAIT)
def main(out, rounds, begin=None):
    key = jax.random.PRNGKey(7); key, a, b, c = jax.random.split(key, 4); pi, v = layers(a, [R.OBS, 128, 128, R.ACTS], .01), layers(b, [R.OBS, 128, 128, 1], 1.); pi[-1] = (*pi[-1], jnp.ones(R.K))
    if begin: d = np.load(begin); pi, v = load(d), load(d, 'v')
    P = (pi, v); opt = optax.chain(optax.clip_by_global_norm(.5), optax.adam(optax.linear_schedule(6e-4, 5e-5, rounds * EPOCHS * PARTS), eps=1e-5)); O = opt.init(P); s = R.start(c, N); bot = jnp.arange(N) < N // 4; past = ~bot & (jnp.arange(N) < N // 2)
    def fresh(key): a, b = jax.random.split(key); s = R.start(a, N); s['edge'] = s['edge'] * jnp.exp(FORM * jax.random.normal(b, (N, 2))); return s
    kind = jnp.arange(N) % 5
    def roll(P, Q, s, key):
        def f(s, k):
            k1, k2, k3, k4, k5 = jax.random.split(k, 5); o, ok = R.look(s), R.can(s); l = logits(P[0], o, ok); a = jax.random.categorical(k1, l); lp = jnp.take_along_axis(jax.nn.log_softmax(l), a[..., None], -1)[..., 0]
            pet = jnp.argmax(s['card'][:, 1, 9:], -1); a = a.at[:, 1].set(jnp.where(bot, bots(k2, s, kind, pet), a[:, 1])); a = a.at[:, 1].set(jnp.where(past, jax.random.categorical(k4, logits(Q, o[:, 1], ok[:, 1])), a[:, 1])); n, i = R.step(s, a)
            r = (i['dealt'] - i['dealt'][:, ::-1]) / 50 + i['won'] * 1. - STYLE * i['off'].sum(-1) + PRIDE * i['proud'] - VARY * i['unused']; new = fresh(k3); d = i['done']; again = d & (jnp.abs(n['hp'][:, 0] - n['hp'][:, 1]) > 35) & (jax.random.uniform(k5, (N,)) < .5); new['card'] = jnp.where(again[:, None, None], s['card'], new['card']); new['edge'] = jnp.where(again[:, None], s['edge'], new['edge'])
            n = {q: jnp.where(d.reshape((1, N, 1, 1) if q == 'late' else (N,) + (1,) * (n[q].ndim - 1)), new[q], n[q]) for q in n}
            return n, (o, ok, a, lp, r, d, run(P[1], o)[..., 0], i['off'], i['won'][:, 0])
        s, tr = jax.lax.scan(f, s, jax.random.split(key, T)); return s, tr, run(P[1], R.look(s))[..., 0]
    def loss(P, o, ok, a, lp, adv, ret, w):
        l = jax.nn.log_softmax(logits(P[0], o, ok)); q = jnp.take_along_axis(l, a[:, None], 1)[:, 0]; ratio = jnp.exp(jnp.clip(q - lp, -5, 5)); ent = -(jnp.exp(l) * jnp.where(ok, l, 0)).sum(-1); W = w.sum()
        return (w * (-jnp.minimum(ratio * adv, jnp.clip(ratio, .8, 1.2) * adv) + .5 * (run(P[1], o)[:, 0] - ret) ** 2 - .02 * ent)).sum() / W, (w * ent).sum() / W
    @jax.jit
    def turn(P, O, Q, s, key):
        k1, k2 = jax.random.split(key); s, (o, ok, a, lp, r, d, val, off, won), last = roll(P, Q, s, k1)
        def back(c, x): g, nv = c; r, d, v = x; nd = 1. - d[:, None]; g = r + GAMMA * nv * nd - v + GAMMA * LAM * nd * g; return (g, v), g
        _, adv = jax.lax.scan(back, (jnp.zeros_like(last), last), (r, d, val), reverse=True); ret = adv + val; w = jnp.ones_like(r).at[:, :, 1].set(jnp.where(bot | past, 0., 1.)); adv = (adv - adv.mean()) / (adv.std() + 1e-6)
        flat = [x.reshape(-1, *x.shape[3:]) for x in (o, ok, a, lp, adv, ret, w)]; n = flat[0].shape[0]
        def ep(c, k):
            idx = jax.random.permutation(k, n).reshape(PARTS, -1)
            def mb(c, i): P, O = c; (_, e), g = jax.value_and_grad(loss, has_aux=True)(P, *[x[i] for x in flat]); u, O = opt.update(g, O, P); return (optax.apply_updates(P, u), O), e
            return jax.lax.scan(mb, c, idx)
        (P, O), e = jax.lax.scan(ep, (P, O), jax.random.split(k2, EPOCHS)); bd = d & bot; return P, O, s, (r.mean(), e.mean(), off[:, :, 0].mean((0, 1)), d.sum(), (bd * (won > 0)).sum() / jnp.maximum(1, bd.sum()))
    save = lambda: np.savez(out, **{f'{n}{i}': np.array(x) for q, pre in ((P[0], ''), (P[1], 'v')) for i, l in enumerate(q) for n, x in zip((pre + 'w', pre + 'b', pre + 'f'), l)})
    t0 = time.time(); old = [P[0]]
    for i in range(rounds):
        key, k = jax.random.split(key); P, O, s, st = turn(P, O, old[np.random.default_rng(i).integers(len(old))], s, k)
        if i % 40 == 39: old = (old + [P[0]])[-12:]
        if i % 20 == 0 or i == rounds - 1: print(i, f'{time.time()-t0:.0f}s reward {st[0]:.4f} surprise {st[1]:.2f} fights {int(st[3])} beats stand-ins {st[4]:.2f} off', np.round(np.array(st[2]), 2), flush=True); save()
if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 600, sys.argv[3] if len(sys.argv) > 3 else None)
