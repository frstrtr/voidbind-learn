#!/usr/bin/env python3
"""Regenerate the two live pages from the nodes' public statistics. Standard library only.

  en/nodes/index.html       the voidbind nodes and the nodes whose operators asked to be listed (tools/nodes.json)
  en/block-time/index.html  expected time between blocks and expected payout per ASIC model, from the current network hashrate

Like tools/proof.py, it runs on a schedule (.github/workflows/pages.yml), because the
pages cannot read the nodes themselves (no connect-src in the CSP, no CORS header on the nodes).
It reads only the voidbind nodes ("ours" in tools/nodes.json). A node listed by its operator
("listed") is never read: the page shows only what the operator gave.

  python3 -I tools/live.py                   read the nodes now, rewrite both pages
  python3 -I tools/live.py --save DIR        also keep every JSON answer under DIR
  python3 -I tools/live.py --input DIR --as-of 2026-12-11T14:30Z
                                             build from JSON saved earlier

A voidbind node that cannot be read stops the run, so the pages keep their last good version.
Only the region between <!-- live:body --> and <!-- /live:body --> is rewritten.
"""
import datetime, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_spec = importlib.util.spec_from_file_location('proof', os.path.join(HERE, 'proof.py'))
proof = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(proof)
esc, a, rate, utc, day = proof.esc, proof.a, proof.rate, proof.utc, proof.day

NODES = json.load(open(os.path.join(HERE, 'nodes.json'), encoding='utf-8'))

DASH_BLOCK_SECONDS = 150          # Dash block target: 2.5 minutes
ASICS = [                         # maker's rated hashrate (asicminervalue.com, checked 2026-12-11)
    ('Antminer D9', 1.77e12, '1.77 TH/s'),
    ('Antminer D7', 1.286e12, '1.286 TH/s'),
]


def key_of(n):
    return 'n_' + ''.join(ch if ch.isalnum() else '_' for ch in n['api'].split('//', 1)[-1])


def read_node(src, n):
    """Read one voidbind node. Listed nodes are never passed here."""
    k = key_of(n)
    ls = src.get(k, 'local_stats', n['api'] + '/local_stats')
    gs = src.get(k, 'global_stats', n['api'] + '/global_stats')
    if ls is None or gs is None:
        raise ValueError('no saved answer for ' + n['api'])
    return ls, gs


def dur(seconds):
    seconds = int(seconds)
    d, h = seconds // 86400, seconds % 86400 // 3600
    if d:
        return f'{d} d {h} h'
    m = seconds % 3600 // 60
    return f'{h} h {m} min' if h else f'{m} min'


def span(seconds):
    """A length of time in the unit a reader would use."""
    if seconds >= 2 * 86400:
        return f'{seconds / 86400:.1f} days'
    if seconds >= 2 * 3600:
        return f'{seconds / 3600:.1f} hours'
    return f'{seconds / 60:.0f} minutes'


# ---------------------------------------------------------------- nodes page

def node_rows(src, entries):
    out = []
    for n in entries:
        ls, gs = read_node(src, n)
        chain = NODES['chains'].get(n['chain'], n['chain'])
        name = a(n['dashboard'], n['name']) if n.get('dashboard') else esc(n['name'])
        version = str(ls.get('version') or '?').split('/', 1)[-1]
        rates = ls.get('miner_hash_rates') or {}
        here = sum(v for v in rates.values() if isinstance(v, (int, float)))
        up = ls.get('uptime') or gs.get('uptime_seconds')
        out.append(f' <tr><td>{name}</td><td>{esc(chain)}</td><td><code>{esc(n["stratum"])}</code></td>'
                   f'<td><code>{esc(version)}</code></td><td>{rate(here) if here else "0"}</td><td>{len(rates)}</td>'
                   f'<td>{dur(up) if up else "&ndash;"}</td></tr>')
    return out


def table(tid, rows):
    head = (' <thead><tr><th>Node</th><th>Share chain</th><th>Stratum</th><th>Version</th>'
            '<th>Hashrate on this node</th><th>Miners on this node</th><th>Up since last restart</th></tr></thead>')
    return '\n'.join([f'<div id="{tid}" class="table-wrap"><table>', head, ' <tbody>'] + rows + [' </tbody>', '</table></div>'])


def listed_table(entries):
    """Nodes listed at their operators' request: only what the operator gave, nothing read."""
    rows = []
    for n in entries:
        chain = NODES['chains'].get(n['chain'], n['chain'])
        dash = a(n['dashboard'], 'dashboard') if n.get('dashboard') else '&ndash;'
        rows.append(f' <tr><td>{esc(n["name"])}</td><td>{esc(chain)}</td><td><code>{esc(n["stratum"])}</code></td>'
                    f'<td>{dash}</td><td>{esc(n.get("added", "&ndash;"))}</td></tr>')
    head = ' <thead><tr><th>Node</th><th>Share chain</th><th>Stratum</th><th>Operator&rsquo;s page</th><th>Listed since</th></tr></thead>'
    return '\n'.join(['<div id="nd-listed" class="table-wrap"><table>', head, ' <tbody>'] + rows + [' </tbody>', '</table></div>'])


def nodes_body(src, as_of):
    ours = node_rows(src, NODES['ours'])
    listed = NODES.get('listed') or []
    parts = [
        f'<p id="nd-sub" class="sub">Read from the voidbind nodes on {day(as_of)}, {as_of.strftime("%H:%M")} UTC; rebuilt every two hours</p>',
        '<p id="nd-intro">This page lists the voidbind c2pool nodes and any node whose operator has asked to be listed. '
        'It does not scan the network and lists no node without its operator&rsquo;s request. '
        'Each figure for a voidbind node is what the node itself reports on its public statistics page (<code>/local_stats</code>, <code>/global_stats</code>). '
        'A listed node is not read: the page shows only what its operator gave.</p>',
        '<h2 id="nd-o-h">voidbind nodes</h2>',
        f'<p id="nd-o-p">There is no node fee on these nodes. {proof.DONATION_TEXT} Log in with your Dash address as the user name (a worker name can follow a dot, for example <code>XyourAddress.rig1</code>) and <code>x</code> as the password.</p>',
        table('nd-ours', ours),
        '<h2 id="nd-l-h">Listed by their operators</h2>',
    ]
    if listed:
        parts.append(listed_table(listed))
    else:
        parts.append('<p id="nd-listed">No node has asked to be listed yet.</p>')
    parts += [
        '<h2 id="nd-a-h">Add your node</h2>',
        '<p id="nd-a-p">Open a pull request that adds your node to <code>tools/nodes.json</code> in '
        + a('https://github.com/frstrtr/voidbind-learn', 'frstrtr/voidbind-learn')
        + ' on GitHub, or open an issue there with the same details. The page shows only what you give:</p>',
        '<ul id="nd-a-list">',
        ' <li>a name for the node, as you want it shown;</li>',
        ' <li>the share chain it mines on;</li>',
        ' <li>the stratum address miners should use;</li>',
        ' <li>optionally, the https address of a page about the node, such as its dashboard, which the page links to.</li>',
        '</ul>',
        '<p id="nd-a-rm">To stop being listed, remove the entry or ask in an issue. The page reads nothing from a listed node, '
        'and no address of any other node is collected: a node only knows its own peers, and those are not shown here.</p>',
    ]
    return '\n'.join(parts)


# ---------------------------------------------------------------- block time page

def chain_facts(src, c):
    gs = proof.node(src, c, '/global_stats')
    raw, blocks = proof.dash_rows(src, c)
    return gs, blocks


def block_time_body(src, as_of):
    main, pub = proof.DASH, proof.DASH_PUBLIC
    gs_m, blocks_m = chain_facts(src, main)
    gs_p, blocks_p = chain_facts(src, pub)
    ls_m = proof.node(src, main, '/local_stats')
    net = gs_m['network_hashrate']
    miner_value = float(ls_m.get('block_value_miner') or 0)
    total_value = float(ls_m.get('block_value') or 0)
    per_day = 86400 / DASH_BLOCK_SECONDS
    day_ago = as_of.timestamp() - 86400

    chains = [('Dash, c2pool share chain', 'dash.voidbind.com:7913', gs_m, blocks_m),
              ('Dash, p2pool-dash share chain', 'dash.voidbind.com:7903', gs_p, blocks_p)]
    pool_rows = []
    for label, port, gs, blocks in chains:
        p = gs['pool_hash_rate']
        expect = DASH_BLOCK_SECONDS * net / p if p else None
        d1 = sum(1 for r in blocks if r['ts'] >= day_ago)
        pool_rows.append(f' <tr><td>{esc(label)}</td><td><code>{esc(port)}</code></td><td>{rate(p)}</td>'
                         f'<td>{span(expect) if expect else "&ndash;"}</td><td>{86400 / expect:.1f}</td><td>{d1}</td></tr>' if expect else
                         f' <tr><td>{esc(label)}</td><td><code>{esc(port)}</code></td><td>{rate(p)}</td><td>&ndash;</td><td>&ndash;</td><td>{d1}</td></tr>')

    asic_rows = []
    for model, h, rated in ASICS:
        share = h / net
        solo = DASH_BLOCK_SECONDS / share
        dash_day = share * per_day * miner_value
        cells = [f'<td>{esc(model)}</td><td>{rated}</td><td>{share * 100:.4f}%</td><td>{span(solo)}</td><td>{dash_day:.4f} DASH</td>']
        for _, _, gs, _ in chains:
            p = gs['pool_hash_rate']
            cells.append(f'<td>{miner_value * h / (p + h):.5f} DASH</td>')
        asic_rows.append(' <tr>' + ''.join(cells) + '</tr>')

    parts = [
        f'<p id="bt-sub" class="sub">Figures from dash.voidbind.com on {day(as_of)}, {as_of.strftime("%H:%M")} UTC; rebuilt every two hours</p>',
        '<p id="bt-intro">How long a miner can expect to wait for a Dash block, and what one ASIC can expect to earn, at the current network hashrate. '
        'Block finding is random: these are averages, and real waits are often much shorter or longer.</p>',
        '<h2 id="bt-n-h">The inputs</h2>',
        '<ul id="bt-n-facts">',
        f' <li><b>Dash network hashrate.</b> {rate(net)}, as the node reports it.</li>',
        f' <li><b>Dash block target.</b> One block every 2.5 minutes, {per_day:.0f} blocks a day.</li>',
        f' <li><b>Miner part of a block.</b> {miner_value:.8f} DASH of the {total_value:.8f} DASH coinbase of the next block, as the node projects it; '
        'the rest goes to the payments Dash itself requires, such as the masternode payment. '
        f'There is no node fee on the voidbind nodes. {proof.DONATION_TEXT[:-1]}; all the rest of the miner part is split among the miners.</li>',
        '</ul>',
        '<h2 id="bt-p-h">Time between pool blocks</h2>',
        '<p id="bt-p-p">Expected time between blocks found by each share chain: the block target multiplied by the network hashrate and divided by the share chain&rsquo;s hashrate. '
        'Each miner with shares in the share chain&rsquo;s window is paid in every block the share chain finds.</p>',
        '<div id="bt-pool" class="table-wrap"><table>',
        ' <thead><tr><th>Share chain</th><th>Stratum</th><th>Pool hashrate</th><th>Expected time between blocks</th><th>Expected blocks a day</th><th>Blocks in the last 24 h</th></tr></thead>',
        ' <tbody>'] + pool_rows + [' </tbody>', '</table></div>',
        '<h2 id="bt-a-h">One ASIC</h2>',
        '<p id="bt-a-p">The expected payout a day does not depend on which share chain you mine on: it is your part of the network hashrate times the miner part of every block. '
        'What the pool changes is how it arrives. Mining alone, one ASIC waits for a whole block. In a share chain it gets a part of every block the share chain finds; '
        'the last two columns show that part at the current hashrates, before your own hashrate changes the split.</p>',
        '<div id="bt-asic" class="table-wrap"><table>',
        ' <thead><tr><th>Model</th><th>Rated hashrate</th><th>Part of the network</th><th>Expected wait for a block, mining alone</th><th>Expected payout a day</th>'
        '<th>Per block, c2pool share chain</th><th>Per block, p2pool-dash share chain</th></tr></thead>',
        ' <tbody>'] + asic_rows + [' </tbody>', '</table></div>',
        '<p id="bt-a-src">Rated hashrates are the maker&rsquo;s figures as listed on asicminervalue.com: Antminer D9 1.77 TH/s at 2839 W, Antminer D7 1.286 TH/s at 3148 W. '
        'A unit in the field can differ. Your part of each block also depends on the work your shares carry in the share chain&rsquo;s window (4,320 shares, about 24 hours at the 20-second share target), '
        'so a new miner&rsquo;s part builds up over about a day of mining.</p>',
        '<p id="bt-a-mat">A payout is an output of the block&rsquo;s coinbase transaction. Dash lets it be spent after 100 confirmations, about 4 hours. '
        '<a href="/en/check-payout/">How to check a payout</a> shows where to find it.</p>',
    ]
    return '\n'.join(parts)


# ---------------------------------------------------------------- writing

def write_region(path, body):
    with open(path, encoding='utf-8') as f:
        s = f.read()
    a_, b_ = '<!-- live:body -->', '<!-- /live:body -->'
    i, j = s.find(a_), s.find(b_)
    if i < 0 or j < 0:
        raise SystemExit('missing live:body markers in ' + path)
    s = s[:i + len(a_)] + '\n' + body + '\n' + s[j:]
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)


def main(argv):
    def opt(name):
        if name in argv:
            return argv[argv.index(name) + 1]
    input_dir, save_dir, as_of = opt('--input'), opt('--save'), opt('--as-of')
    if input_dir and not as_of:
        raise SystemExit('--input needs --as-of (the time the saved JSON was read)')
    as_of = (datetime.datetime.strptime(as_of.replace('Z', ''), '%Y-%m-%dT%H:%M').replace(tzinfo=datetime.timezone.utc)
             if as_of else datetime.datetime.now(datetime.timezone.utc).replace(second=0, microsecond=0))
    src = proof.Source(input_dir, save_dir)
    nodes = nodes_body(src, as_of)
    bt = block_time_body(src, as_of)
    write_region(os.path.join(ROOT, 'en', 'nodes', 'index.html'), nodes)
    write_region(os.path.join(ROOT, 'en', 'block-time', 'index.html'), bt)
    print(f'live: nodes and block-time pages rewritten for {as_of:%Y-%m-%d %H:%M} UTC')


if __name__ == '__main__':
    main(sys.argv[1:])
