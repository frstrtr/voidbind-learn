#!/usr/bin/env python3
"""Regenerate the proof page (en/proof/index.html) from the voidbind nodes. Standard library only.

The page cannot read the nodes itself: the site's Content-Security-Policy has no
connect-src, and the c2pool nodes send no CORS header. So its figures are a dated
snapshot written by this script, which .github/workflows/pages.yml runs on a schedule.

  python3 -I tools/proof.py                         read both Dash share chains on the voidbind nodes now, rewrite the page
  python3 -I tools/proof.py --explorer              also read each latest block's coinbase from the public explorer
                                                    (insight.dash.org, litecoinspace.org) and list its outputs one by one
  python3 -I tools/proof.py --with-ltc              also the Litecoin + Dogecoin section (ltc.voidbind.com)
  python3 -I tools/proof.py --save DIR              also keep every JSON answer under DIR
  python3 -I tools/proof.py --input DIR --as-of 2026-12-11T13:15Z
                                                    build from JSON saved earlier, dated with the time it was read

Without --explorer the script reads only the voidbind nodes' public statistics; each block
is still linked to the explorer, where its coinbase can be read. Miner addresses are shown
shortened; only c2pool's own donation address is shown in full.

Only the region between <!-- proof:body --> and <!-- /proof:body --> is rewritten.
Run `python3 -I tools/site.py check` afterwards.
"""
import datetime, html, json, os, re, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, 'en', 'proof', 'index.html')
UA = 'learn-voidbind-proof/1'

BLOCK_ROWS = 20      # latest blocks listed per chain
PAYOUT_BLOCKS = 6    # latest blocks whose coinbase outputs are listed one by one (--explorer)
EXPLORER = False     # set by --explorer

# The author donation of the voidbind nodes (their --give-author), the only place of this number in tools/.
# Fixed text, not read from /local_stats: not every node's build reports it there yet (author_fee_percent).
AUTHOR_DONATION = '0.5%'
DONATION_TEXT = f'{AUTHOR_DONATION} of each share mined to a valid payout address goes to the authors of the program (author donation).'

DASH = {
    'key': 'dash', 'name': 'Dash', 'unit': 'DASH', 'small': 'duff',
    'node': 'https://dash.voidbind.com',
    'api': 'https://insight.dash.org/insight-api',
    'ui': 'https://insight.dash.org/insight',
    'ui_name': 'insight.dash.org',
    # c2pool's donation output on Dash (README, "merged coinbase"; DONATE.md)
    'donation_scripts': {'76a91420cb5c22b1e4d5947e5c112c7696b51ad9af3c6188ac'},
}
DASH_PUBLIC = dict(DASH, key='dashpub', node='https://dash.voidbind.com/api/public')
LTC = {
    'key': 'ltc', 'name': 'Litecoin', 'unit': 'LTC', 'small': 'litoshi',
    'node': 'https://ltc.voidbind.com',
    'api': 'https://litecoinspace.org/api',
    'ui': 'https://litecoinspace.org',
    'ui_name': 'litecoinspace.org',
    # src/impl/ltc/config_pool.hpp: donation P2SH MLhSmVQxMusLE3pjGFvp4unFckgjeD8LUA
    'donation_scripts': {'a9148c6272621d89e8fa526dd86acff60c7136be8e8587'},
}


# ---------------------------------------------------------------- reading

class Source:
    """Reads a URL, or the copy saved under --input; keeps a copy under --save."""

    def __init__(self, input_dir=None, save_dir=None):
        self.input_dir, self.save_dir = input_dir, save_dir
        self.cache = {}

    def get(self, chain_key, name, url):
        k = (chain_key, name)
        if k not in self.cache:
            self.cache[k] = self._get(chain_key, name, url)
        return self.cache[k]

    def _get(self, chain_key, name, url):
        if self.input_dir:
            fp = os.path.join(self.input_dir, chain_key, name + '.json')
            if not os.path.exists(fp):
                return None
            with open(fp, encoding='utf-8') as f:
                return json.load(f)
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/json'})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode('utf-8'))
        if self.save_dir:
            fp = os.path.join(self.save_dir, chain_key, name + '.json')
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            with open(fp, 'w', encoding='utf-8') as f:
                json.dump(data, f)
        if '/api' in url or 'insight-api' in url:
            time.sleep(0.5)   # be polite to the public explorers
        return data


def node(src, c, ep):
    return src.get(c['key'], ep.strip('/'), c['node'] + ep)


def dash_coinbase(src, block_hash):
    """Coinbase outputs of a Dash block as [(value_str, address_or_None, script_hex)]."""
    tx = src.get('dash', 'coinbase/' + block_hash, None) if src.input_dir else None
    if tx is None:
        blk = src.get('dash', 'block/' + block_hash, DASH['api'] + '/block/' + block_hash)
        txid = blk['tx'][0]
        tx = src.get('dash', 'coinbase/' + block_hash, DASH['api'] + '/tx/' + txid)
    outs = []
    for o in tx['vout']:
        spk = o.get('scriptPubKey', {})
        addrs = spk.get('addresses') or []
        outs.append((o['value'], addrs[0] if addrs else None, spk.get('hex', '')))
    return tx['txid'], outs


def ltc_coinbase(src, block_hash):
    tx = src.get('ltc', 'coinbase/' + block_hash, None) if src.input_dir else None
    if tx is None:
        txid = src.get('ltc', 'txid0/' + block_hash, LTC['api'] + f'/block/{block_hash}/txid/0')
        tx = src.get('ltc', 'coinbase/' + block_hash, LTC['api'] + '/tx/' + txid)
    outs = [(f"{o['value'] / 1e8:.8f}", o.get('scriptpubkey_address'), o.get('scriptpubkey', '')) for o in tx['vout']]
    return tx['txid'], outs


# ---------------------------------------------------------------- classifying outputs

def classify(c, outs):
    """Label each coinbase output. c2pool's coinbase order (src/impl/dash/coinbase_builder.hpp):
    miners (PPLNS) first, then the payments the coin requires, then the donation output,
    then the OP_RETURN share-chain commitment."""
    labels = []
    required_from = None
    if c['key'] == 'dash':
        # Dash Platform's share is an OP_RETURN with value; it opens the required payments.
        for i, (v, a, h) in enumerate(outs):
            if h.startswith('6a') and float(v) > 0:
                required_from = i; break
    for i, (v, a, h) in enumerate(outs):
        if h in c['donation_scripts']:
            labels.append('c2pool donation output')
        elif h.startswith('6a24aa21a9ed'):
            labels.append('witness commitment (Litecoin rule, no value)')
        elif h.startswith('6a') and float(v) == 0:
            labels.append('share chain commitment (OP_RETURN, no value)')
        elif h.startswith('6a'):
            labels.append('Dash Platform share of the masternode reward (Dash rule)')
        elif c['key'] == 'dash' and required_from is not None and i > required_from:
            labels.append('masternode or superblock payment (Dash rule)')
        elif c['key'] == 'dash' and required_from is None:
            labels.append('paid to address')
        else:
            labels.append('miner (PPLNS)')
    return labels


# ---------------------------------------------------------------- html helpers

def esc(s):
    return html.escape(str(s), quote=True)


def utc(ts, secs=False):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime('%Y-%m-%d %H:%M' + (':%S' if secs else '') + ' UTC')


def day(dt):
    return f'{dt.day} {dt.strftime("%B %Y")}'


def rate(hps):
    for unit, f in (('PH/s', 1e15), ('TH/s', 1e12), ('GH/s', 1e9), ('MH/s', 1e6)):
        if hps >= f:
            return f'{hps / f:.2f} {unit}'
    return f'{hps:.0f} H/s'


def a(url, text):
    return f'<a href="{esc(url)}">{esc(text)}</a>'


def code_a(url, text):
    return f'<a href="{esc(url)}"><code>{esc(text)}</code></a>'


def short(h):
    return h[:10] + '…' + h[-6:]


def short_addr(addr):
    """A miner's address, shortened: enough to recognise your own, not a list of everyone's."""
    return addr[:6] + '…' + addr[-4:]


def pct(x):
    return f'{x:g}%'


# ---------------------------------------------------------------- sections

def blocks_table(c, rows, bid):
    out = [f'<div id="{bid}" class="table-wrap"><table>',
           f' <thead><tr><th>Height</th><th>Time (UTC)</th><th>Coinbase total ({c["unit"]})</th><th>Block hash</th></tr></thead>',
           ' <tbody>']
    for r in rows:
        val = f'{r["block_reward"]:.8f}' if r.get('block_reward') else '–'
        out.append(f' <tr><td>{a(c["ui"] + "/block/" + r["hash"], r["height"])}</td><td>{utc(r["ts"])[:-4]}</td>'
                   f'<td>{val}</td><td>{code_a(c["ui"] + "/block/" + r["hash"], short(r["hash"]))}</td></tr>')
    out += [' </tbody>', '</table></div>']
    return '\n'.join(out)


def payout_blocks(c, src, rows, prefix):
    out = []
    fetch = dash_coinbase if c['key'] == 'dash' else ltc_coinbase
    for n, r in enumerate(rows, 1):
        txid, outs = fetch(src, r['hash'])
        labels = classify(c, outs)
        total = sum(float(v) for v, _, _ in outs)
        out.append(f'<h3 id="{prefix}-{n}h">Block {a(c["ui"] + "/block/" + r["hash"], r["height"])}, {utc(r["ts"])}</h3>')
        out.append(f'<p id="{prefix}-{n}p">Coinbase transaction {code_a(c["ui"] + "/tx/" + txid, short(txid))}, '
                   f'{len(outs)} outputs, {total:.8f} {c["unit"]} in total.</p>')
        t = [f'<div id="{prefix}-{n}t" class="table-wrap"><table>',
             f' <thead><tr><th>#</th><th>{c["unit"]}</th><th>Paid to</th><th>What it is</th></tr></thead>', ' <tbody>']
        for i, ((v, addr, _), lab) in enumerate(zip(outs, labels)):
            if not addr:
                to = '<span class="label">no address (OP_RETURN)</span>'
            elif lab == 'c2pool donation output':
                to = code_a(c['ui'] + '/address/' + addr, addr)
            else:
                to = f'<code>{esc(short_addr(addr))}</code>'
            t.append(f' <tr><td>{i}</td><td>{esc(v)}</td><td>{to}</td><td>{esc(lab)}</td></tr>')
        t += [' </tbody>', '</table></div>']
        out.append('\n'.join(t))
    return '\n'.join(out)


def donation_note(c, src, rows):
    fetch = dash_coinbase if c['key'] == 'dash' else ltc_coinbase
    vals = sorted({v for r in rows for v, _, h in fetch(src, r['hash'])[1] if h in c['donation_scripts']})
    if not vals:
        return 'nothing'
    return (vals[0] if len(vals) == 1 else f'between {vals[0]} and {vals[-1]}') + f' {c["unit"]} per block'


def summary(rows):
    first = rows[0] if rows else {}
    return {k: first.get(k) for k in ('blocks_found', 'blocks_expected', 'pool_avg_luck', 'pool_luck_ci95_low', 'pool_luck_ci95_high')}


def dash_section(src, as_of):
    c = DASH
    info, fee, ls, gs = (node(src, c, e) for e in ('/node_info', '/fee', '/local_stats', '/global_stats'))
    raw, rows = dash_rows(src, c)
    s = summary(raw)
    found = s['blocks_found'] or len(rows)
    statuses = {}
    for r in rows:
        statuses[r.get('status', '?')] = statuses.get(r.get('status', '?'), 0) + 1
    up_since = as_of - datetime.timedelta(seconds=int(ls.get('uptime') or gs.get('uptime_seconds') or 0))
    version = info['version'].split('/', 1)[-1]
    share = gs['pool_hash_rate'] / gs['network_hashrate'] * 100 if gs.get('network_hashrate') else 0
    luck = ''
    if s['blocks_expected']:
        luck = (f' Over the same time the node expected {s["blocks_expected"]:.1f} blocks from the share chain&rsquo;s hashrate'
                + (f' (its luck estimate: {s["pool_avg_luck"]:.1f}%, 95% range {s["pool_luck_ci95_low"]:.1f}&ndash;{s["pool_luck_ci95_high"]:.1f}%)' if s['pool_avg_luck'] else '')
                + '.')
    st = ', '.join(f'{n} {k}' for k, n in sorted(statuses.items()))
    parts = [
        '<h2 id="pr-d-h">Dash: the c2pool share chain on dash.voidbind.com</h2>',
        '<ul id="pr-d-facts">',
        f' <li><b>Node.</b> {a(c["node"] + "/", "dash.voidbind.com")} runs c2pool <code>{esc(version)}</code> on the c2pool Dash share chain (stratum port {esc(info.get("worker_port", 7913))}). The figures in this section are this node&rsquo;s.</li>',
        f' <li><b>Fees on this node.</b> Node fee {pct(float(fee))}. {DONATION_TEXT} Payout scheme: {esc(ls.get("payment_scheme", "PPLNS"))}.</li>',
        f' <li><b>Blocks.</b> {found} Dash blocks found by the share chain, recorded by this node between {utc(rows[-1]["ts"])} and {utc(rows[0]["ts"])}.{luck}</li>' if rows else ' <li><b>Blocks.</b> none recorded.</li>',
        f' <li><b>Hashrate.</b> Share chain {rate(gs["pool_hash_rate"])}; Dash network {rate(gs["network_hashrate"])} ({share:.1f}% of it).</li>',
        f' <li><b>Miners.</b> {gs.get("unique_miners", "?")} payout addresses in the share chain&rsquo;s PPLNS window; {ls.get("miner_count", "?")} miners connected to this node itself at that moment. The node records every block the share chain finds, whichever node the miner used.</li>',
        f' <li><b>Uptime.</b> Node process running since {utc(int(up_since.timestamp()))} (its last restart); status &ldquo;{esc(gs.get("status", "?"))}&rdquo;. Its block record starts on {utc(rows[-1]["ts"])[:10]}.</li>' if rows else '',
        '</ul>',
        f'<h3 id="pr-d-bh">Latest {min(BLOCK_ROWS, len(rows))} blocks</h3>',
        f'<p id="pr-d-bp">Each height and hash opens the block on {a(c["ui"] + "/", c["ui_name"])}, the public Dash explorer. The node&rsquo;s own list of all {found} blocks is on its {a(c["node"] + "/", "dashboard")}.</p>',
        blocks_table(c, rows[:BLOCK_ROWS], 'pr-d-blocks'),
        *payout_part(c, src, rows, PAYOUT_BLOCKS, 'pr-d', 'pr-dp', 'each block&rsquo;s', 'these blocks'),
        '<h3 id="pr-d-ch">Connect</h3>',
        '<pre id="pr-d-conn"><code>URL       stratum+tcp://dash.voidbind.com:7913   c2pool share chain (this section)\n'
        '          stratum+tcp://dash.voidbind.com:7903   p2pool-dash compatible share chain\n'
        '          stratum+tcp://109.123.238.32:7913      mirror (same ports)\n'
        'Username  your Dash address\n'
        'Password  x</code></pre>',
    ]
    return '\n'.join(p for p in parts if p), as_of


def payout_part(c, src, rows, count, sec, prefix, whose, these):
    """The payouts heading, its paragraph and, with --explorer, one table per block."""
    n = min(count, len(rows))
    if not EXPLORER:
        return [f'<h3 id="{sec}-ph">Payouts</h3>',
                f'<p id="{sec}-pp">Each block above opens on {a(c["ui"] + "/", c["ui_name"])}. Its first transaction is the coinbase, and its outputs are the payouts, '
                f'in the order given at the top of this page. A coinbase output can be spent after 100 confirmations. '
                f'{a("/en/check-payout/", "Check a payout")} shows how to find your own.</p>']
    title = 'block' if n == 1 else f'{n} blocks'
    return [f'<h3 id="{sec}-ph">Payouts in the latest {title}</h3>',
            f'<p id="{sec}-pp">Every output of {whose} coinbase transaction, in order, as {esc(c["ui_name"])} shows it. The miner outputs are the payouts: there is no pool wallet in between; miner addresses are shortened here and shown in full on the explorer. A coinbase output can be spent after 100 confirmations. '
            f'c2pool&rsquo;s donation output takes the rounding remainder of the PPLNS split (at least 1 {c["small"]}) and any dev fee carried by the shares in the window; in {these} it received {donation_note(c, src, rows[:n])}.</p>',
            payout_blocks(c, src, rows[:n], prefix)]


def dash_rows(src, c):
    raw = node(src, c, '/recent_blocks') or []
    return raw, sorted((r for r in raw if r.get('chain', 'DASH') == 'DASH' and r.get('main_chain', True)), key=lambda r: -r['ts'])


def share_txt(gs):
    if not gs.get('network_hashrate'):
        return '&ndash;'
    x = gs['pool_hash_rate'] / gs['network_hashrate'] * 100
    return f'{x:.2f}%' if x >= 0.01 else f'{x:.4f}%'


def stats_table(src, as_of, with_ltc):
    """One row per share chain the voidbind nodes run: the pool-stats view."""
    day_ago = as_of.timestamp() - 86400
    rows = []
    for c, label, port in ((DASH, 'Dash, c2pool share chain', 'dash.voidbind.com:7913'),
                           (DASH_PUBLIC, 'Dash, p2pool-dash share chain', 'dash.voidbind.com:7903')):
        gs = node(src, c, '/global_stats')
        raw, blocks = dash_rows(src, c)
        found = summary(raw)['blocks_found'] or len(blocks)
        rows.append((label, port, gs, found, sum(1 for r in blocks if r['ts'] >= day_ago), blocks[0]['ts'] if blocks else None))
    if with_ltc:
        gs = node(src, LTC, '/global_stats')
        raw = node(src, LTC, '/recent_blocks') or []
        lb = sorted((r for r in raw if r.get('chain') == 'LTC' and r.get('main_chain') and r.get('status') == 'confirmed'
                     and r.get('found_by') != 'unknown'), key=lambda r: -r['ts'])
        md = sorted((m for m in (node(src, LTC, '/recent_merged_blocks') or []) if m.get('main_chain') and m.get('verified')),
                    key=lambda m: -m['ts'])
        rows.append(('Litecoin, c2pool share chain', 'ltc.voidbind.com:9327', gs, len(lb), sum(1 for r in lb if r['ts'] >= day_ago), lb[0]['ts'] if lb else None))
        rows.append(('Dogecoin, merge-mined with Litecoin', 'same as Litecoin', None, len(md), sum(1 for m in md if m['ts'] >= day_ago), md[0]['ts'] if md else None))
    out = ['<div id="pr-stats" class="table-wrap"><table>',
           ' <thead><tr><th>Share chain</th><th>Stratum</th><th>Pool hashrate</th><th>Network share</th><th>Payout addresses</th><th>Blocks recorded</th><th>Last 24 h</th><th>Last block (UTC)</th></tr></thead>',
           ' <tbody>']
    for label, port, gs, found, d1, last in rows:
        hr = rate(gs['pool_hash_rate']) if gs else 'as Litecoin'
        sh = share_txt(gs) if gs else '&ndash;'
        mi = esc(gs.get('unique_miners', '?')) if gs else '&ndash;'
        out.append(f' <tr><td>{esc(label)}</td><td><code>{esc(port)}</code></td><td>{hr}</td><td>{sh}</td><td>{mi}</td>'
                   f'<td>{found}</td><td>{d1}</td><td>{utc(last)[:-4] if last else "&ndash;"}</td></tr>')
    out += [' </tbody>', '</table></div>']
    return '\n'.join(out)


def public_section(src, as_of):
    c = DASH_PUBLIC
    info, ls, gs = (node(src, c, e) for e in ('/node_info', '/local_stats', '/global_stats'))
    raw, rows = dash_rows(src, c)
    found = summary(raw)['blocks_found'] or len(rows)
    up_since = as_of - datetime.timedelta(seconds=int(ls.get('uptime') or gs.get('uptime_seconds') or 0))
    version = (ls.get('version') or (info or {}).get('version') or '?').split('/', 1)[-1]
    share = gs['pool_hash_rate'] / gs['network_hashrate'] * 100 if gs.get('network_hashrate') else 0
    parts = [
        '<h2 id="pr-q-h">Dash: the p2pool-dash share chain</h2>',
        '<ul id="pr-q-facts">',
        f' <li><b>Node.</b> The same host runs a second c2pool node, version <code>{esc(version)}</code>, on the public p2pool-dash share chain (stratum port 7903), the chain that the original p2pool-dash software uses. Its figures are on its {a("https://dash.voidbind.com/dashboard.html?api=%2Fapi%2Fpublic", "dashboard")}.</li>',
        f' <li><b>Fees on this node.</b> Node fee {pct(float(ls.get("fee_percent", ls.get("fee", 0))))}. {DONATION_TEXT}</li>',
        f' <li><b>Blocks.</b> {found} Dash blocks found by this share chain and recorded by the node between {utc(rows[-1]["ts"])} and {utc(rows[0]["ts"])}. Each node on a share chain builds its own coinbase, so the output order described above applies to blocks built by c2pool.</li>' if rows else ' <li><b>Blocks.</b> none recorded.</li>',
        f' <li><b>Hashrate.</b> Share chain {rate(gs["pool_hash_rate"])}; Dash network {rate(gs["network_hashrate"])} ({share:.2f}% of it).</li>',
        f' <li><b>Miners.</b> {gs.get("unique_miners", "?")} payout addresses in the share chain&rsquo;s PPLNS window.</li>',
        f' <li><b>Uptime.</b> Node process running since {utc(int(up_since.timestamp()))} (its last restart); status &ldquo;{esc(gs.get("status", "?"))}&rdquo;.</li>',
        '</ul>',
        f'<h3 id="pr-q-bh">Latest {min(BLOCK_ROWS, len(rows))} blocks</h3>',
        f'<p id="pr-q-bp">Each height and hash opens the block on {a(c["ui"] + "/", c["ui_name"])}, where its coinbase outputs can be read.</p>',
        blocks_table(c, rows[:BLOCK_ROWS], 'pr-q-blocks'),
    ]
    return '\n'.join(p for p in parts if p)


def ltc_section(src, as_of):
    c = LTC
    info, fee, ls, gs = (node(src, c, e) for e in ('/node_info', '/fee', '/local_stats', '/global_stats'))
    raw = node(src, c, '/recent_blocks') or []
    # Only Litecoin main-chain blocks that the share chain found (not relayed rows of unknown origin).
    rows = sorted((r for r in raw if r.get('chain') == 'LTC' and r.get('main_chain') and r.get('status') == 'confirmed'
                   and r.get('found_by') != 'unknown'), key=lambda r: -r['ts'])
    merged = sorted((m for m in (node(src, c, '/recent_merged_blocks') or []) if m.get('main_chain') and m.get('verified')),
                    key=lambda m: -m['ts'])
    up_since = as_of - datetime.timedelta(seconds=int(ls.get('uptime') or gs.get('uptime_seconds') or 0))
    version = info['version'].split('/', 1)[-1]
    mt = ['<div id="pr-l-doge" class="table-wrap"><table>',
          ' <thead><tr><th>Dogecoin height</th><th>Time (UTC)</th><th>Block hash</th></tr></thead>', ' <tbody>']
    for m in merged[:BLOCK_ROWS]:
        mt.append(f' <tr><td>{a(m["explorer_url"], m["height"])}</td><td>{utc(m["ts"])[:-4]}</td><td>{code_a(m["explorer_url"], short(m["pow_hash"]))}</td></tr>')
    mt += [' </tbody>', '</table></div>']
    parts = [
        '<h2 id="pr-l-h">Litecoin + Dogecoin: ltc.voidbind.com</h2>',
        '<ul id="pr-l-facts">',
        f' <li><b>Node.</b> {a(c["node"] + "/", "ltc.voidbind.com")} runs c2pool <code>{esc(version)}</code> on the c2pool Litecoin share chain, merge-mining Dogecoin (stratum port {esc(info.get("worker_port", 9327))}).</li>',
        f' <li><b>Fees on this node.</b> Node fee {pct(float(fee))} on Litecoin and Dogecoin. {DONATION_TEXT} Payout scheme: PPLNS.</li>',
        f' <li><b>Blocks.</b> {len(rows)} Litecoin blocks and {len(merged)} Dogecoin blocks found by the share chain and recorded by this node, the latest on {utc(rows[0]["ts"])[:10]} (Litecoin) and {utc(merged[0]["ts"])[:10]} (Dogecoin).</li>' if rows and merged else '',
        f' <li><b>Hashrate.</b> Share chain {rate(gs["pool_hash_rate"])}; Litecoin network {rate(gs["network_hashrate"])}. At this share a Litecoin block is expected about every {gs["network_hashrate"] / gs["pool_hash_rate"] * 150 / 86400:.0f} days.</li>',
        f' <li><b>Miners.</b> {gs.get("unique_miners", "?")} payout addresses in the share chain&rsquo;s PPLNS window.</li>',
        f' <li><b>Uptime.</b> Node process running since {utc(int(up_since.timestamp()))} (its last restart); status &ldquo;{esc(gs.get("status", "?"))}&rdquo;.</li>',
        '</ul>',
        '<h3 id="pr-l-bh">Litecoin blocks</h3>',
        blocks_table(c, rows[:BLOCK_ROWS], 'pr-l-blocks'),
        *payout_part(c, src, rows, 1, 'pr-l', 'pr-lp', 'the block&rsquo;s', 'this block'),
        '<p id="pr-l-dp">The Dogecoin coinbase of a merged block pays the miners of the same share chain, each to the Dogecoin address of the same key.</p>',
        '<h3 id="pr-l-mh">Dogecoin blocks</h3>',
        '\n'.join(mt),
        '<h3 id="pr-l-ch">Connect</h3>',
        '<pre id="pr-l-conn"><code>URL       stratum+tcp://ltc.voidbind.com:9327\n'
        'Username  your Litecoin address, optionally .workername\n'
        'Password  x\n'
        'Dogecoin  paid automatically to the address of the same key</code></pre>',
    ]
    return '\n'.join(p for p in parts if p)


def build(src, as_of, with_ltc):
    dash, _ = dash_section(src, as_of)
    head = [
        f'<p id="pr-sub" class="sub">Read from the nodes{" and the public explorers" if EXPLORER else ""} on {day(as_of)}, {as_of.strftime("%H:%M")} UTC</p>',
        '<p id="pr-intro">This page lists the blocks that c2pool share chains found as recorded by the public voidbind nodes'
        + (', and every coinbase output of the latest of them,' if EXPLORER else ',') + ' each linked to a public block explorer so it can be checked without trusting this site. '
        'In c2pool there is no pool wallet: a block&rsquo;s own coinbase transaction pays the miners. The order of the outputs is fixed: miners first, then the payments the coin itself requires, then c2pool&rsquo;s donation output, then an OP_RETURN that commits to the share chain.</p>',
        '<p id="pr-regen">The page is rebuilt every two hours by <code>tools/proof.py</code> in this site&rsquo;s repository, which reads the voidbind nodes&rsquo; public statistics (<code>/recent_blocks</code>, <code>/global_stats</code>, <code>/local_stats</code>, <code>/fee</code>)'
        + (' and the explorers&rsquo; APIs' if EXPLORER else '') + '. The live figures are on each node&rsquo;s dashboard.</p>',
        '<h2 id="pr-s-h">Pool stats</h2>',
        stats_table(src, as_of, with_ltc),
    ]
    body = '\n'.join(head) + '\n' + dash + '\n' + public_section(src, as_of)
    if with_ltc:
        body += '\n' + ltc_section(src, as_of)
    return body


def write_page(body, as_of):
    with open(PAGE, encoding='utf-8') as f:
        s = f.read()
    a_, b_ = '<!-- proof:body -->', '<!-- /proof:body -->'
    i, j = s.find(a_), s.find(b_)
    if i < 0 or j < 0:
        raise SystemExit('missing proof:body markers in ' + PAGE)
    s = s[:i + len(a_)] + '\n' + body + '\n' + s[j:]
    with open(PAGE, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)


def main(argv):
    global EXPLORER
    with_ltc = '--with-ltc' in argv
    EXPLORER = '--explorer' in argv
    def opt(name):
        if name in argv:
            return argv[argv.index(name) + 1]
    input_dir, save_dir, as_of = opt('--input'), opt('--save'), opt('--as-of')
    if input_dir and not as_of:
        raise SystemExit('--input needs --as-of (the time the saved JSON was read)')
    as_of = (datetime.datetime.strptime(as_of.replace('Z', ''), '%Y-%m-%dT%H:%M').replace(tzinfo=datetime.timezone.utc)
             if as_of else datetime.datetime.now(datetime.timezone.utc).replace(second=0, microsecond=0))
    src = Source(input_dir, save_dir)
    write_page(build(src, as_of, with_ltc), as_of)
    print(f'proof: page rewritten for {as_of:%Y-%m-%d %H:%M} UTC' + (' with the Litecoin section' if with_ltc else ''))


if __name__ == '__main__':
    main(sys.argv[1:])
