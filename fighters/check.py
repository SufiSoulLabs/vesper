"""One bout written down for check.mjs, which plays the same moves with fighter.js: python check.py model.npz OUT.json [seed]. Try several seeds: one seed missed a rounding slip at exactly 0.6 s"""
import sys, json, jax, jax.numpy as jnp, numpy as np, ring as R, train as T
d = np.load(sys.argv[1]); p = [(jnp.array(d[f'w{i}']), jnp.array(d[f'b{i}'])) for i in range(3)]; n = 24; s = R.start(jax.random.PRNGKey(int(sys.argv[3]) if len(sys.argv) > 3 else 3), n); s0 = s; key = jax.random.PRNGKey(4); rows = []; f = jax.jit(lambda s, k: (lambda o, ok: (o, T.logits(p, o, ok), jax.random.categorical(k, T.logits(p, o, ok) * .5)))(R.look(s), R.can(s))); g = jax.jit(R.step)
for t in range(150):
    key, k = jax.random.split(key); o, l, a = f(s, k); s, i = g(s, a); rows.append(dict(o=np.round(np.array(o), 5).tolist(), l=np.round(np.array(l), 4).tolist(), a=np.array(a).tolist(), hp=np.round(np.array(s['hp']), 4).tolist(), x=np.round(np.array(s['x']), 4).tolist(), done=np.array(i['done']).tolist()))
json.dump(dict(names=R.NAMES, card=np.array(s0['card']).tolist(), edge=np.array(s0['edge'], float).tolist(), x=np.array(s0['x']).tolist(), rows=rows), open(sys.argv[2], 'w'))
