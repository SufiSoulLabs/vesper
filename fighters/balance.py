"""How fair are the styles, with the edges they have? python fighters/balance.py model.npz [rounds]   With rounds it also finds each style's edge and writes edges.json.
Every named style meets others at random. The edge is a small factor on the blows it deals, so that every style starts with a fair chance; the owner's rule."""
import sys, json, pathlib, jax, jax.numpy as jnp, numpy as np, ring as R, train as T
here = pathlib.Path(__file__).parent; NAMES = list(json.loads((here / 'styles.json').read_text())); n = len(NAMES); EACH = 24
def meet(p, key, edge):
    k1, k2, k3 = jax.random.split(key, 3); N = n * EACH; a = jnp.tile(jnp.arange(n), EACH); b = (a + jax.random.randint(k1, (N,), 1, n)) % n; s = R.start(k2, N); s['card'] = jnp.stack([R.BOOK[a], R.BOOK[b]], 1); s['edge'] = jnp.stack([edge[a], edge[b]], 1)
    def f(c, k): s, over, won, ko, t = c; q = jax.random.categorical(k, T.logits(p, R.look(s), R.can(s))); m, i = R.step(s, q); new = i['done'] & ~over; return (m, over | i['done'], jnp.where(new, i['won'][:, 0], won), ko | (new & (m['hp'] <= 0).any(1)), t + ~over * R.DT), None
    (s, over, won, ko, t), _ = jax.lax.scan(f, (s, jnp.zeros(N, bool), jnp.zeros(N), jnp.zeros(N, bool), jnp.zeros(N)), jax.random.split(k3, 452)); return a, b, won, ko.mean(), t.mean()
meet = jax.jit(meet)
def rates(p, key, edge, times): 
    w, c, ko, t = np.zeros(n), np.zeros(n), [], []
    for k in jax.random.split(key, times): a, b, won, o, u = map(np.array, meet(p, k, jnp.array(edge))); s = (won + 1) / 2; np.add.at(w, a, s); np.add.at(w, b, 1 - s); np.add.at(c, a, 1); np.add.at(c, b, 1); ko.append(o); t.append(u)
    return w / c, c.mean(), np.mean(ko), np.mean(t)
def tell(w, c, ko, t):
    o = np.argsort(w); print(f'{c:.0f} bouts each, {t:.0f} s long, {ko:.0%} knockouts. Styles winning 40 to 60%: {np.mean((w > .4) & (w < .6)):.0%}, 30 to 70%: {np.mean((w > .3) & (w < .7)):.0%}'); print('  weakest', [(NAMES[i], round(w[i], 2)) for i in o[:6]]); print('  strongest', [(NAMES[i], round(w[i], 2)) for i in o[-6:]])
    X = np.array(R.BOOK); print('  helps to win:', {t: round(float(np.corrcoef(X[:, i], w)[0, 1]), 2) for i, t in enumerate(R.TRAITS)}, 'kicks among favourites', round(float(np.corrcoef(X[:, 9:] @ np.array(R.LEG), w)[0, 1]), 2))
if __name__ == '__main__':
    d = np.load(sys.argv[1]); p = [(jnp.array(d[f'w{i}']), jnp.array(d[f'b{i}'])) for i in range(3)]; key = jax.random.PRNGKey(5); edge = np.array(R.EDGE); tell(*rates(p, key, edge, 4)); go = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    for i in range(go): key, k = jax.random.split(key); w, *_ = rates(p, k, edge, 3); edge = np.clip(edge * np.exp(-(1.2 if i < go // 2 else .5) * (w - .5)), .5, 2); edge /= np.exp(np.log(edge).mean())
    if go: tell(*rates(p, jax.random.PRNGKey(99), edge, 6)); print('  edges from', edge.min().round(2), 'to', edge.max().round(2)); (here / 'edges.json').write_text(json.dumps({k: round(float(e), 3) for k, e in zip(NAMES, edge)}, separators=(',', ':')))
