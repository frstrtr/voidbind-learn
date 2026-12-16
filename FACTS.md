# FACTS: sources for every checked claim (EN set)

c2pool source: `frstrtr/c2pool` master @ `58728c9fff378dbf89ae26904df01d41a0d56283` (2026-11-27 16:07 +04), latest release tag `v0.2.12.16` (2026-11-25).
Bitcoin Core source: tag `v28.1` unless stated. Paths below are relative to those trees.
Original pages: the Google Site https://sites.google.com/view/p2pool-scientific-basics/main and the `gh-pages` branch of `frstrtr/c2pool` @ `9d2e6c7` (https://frstrtr.github.io/c2pool/).

Legend: **C** = changed from the original text, **N** = new text, **K** = kept from the original and re-checked, **H** = kept as dated history, not re-verified.

## c2pool-today (N)
| Claim | Source |
|---|---|
| C++ reimplementation of p2pool, V36 share format, one binary per parent chain | README.md:6, 187 |
| Chain table (algorithms, merged children, status words) | README.md:189-197 |
| "Live" definition; only LTC and Dash in production | README.md:199-203 |
| DGB runs Scrypt as a standalone parent, not an AuxPoW child; mainnet only | README.md:194, 205 |
| BIP-110: SHA256d below 961640, BLAKE2b from it | README.md:154-157, 207 |
| Monero row quoted verbatim; "Mainnet pool mode is disabled in code" | README.md:197, 283-289 |
| LTC/DOGE embedded nodes: header sync over P2P, UTXO for fees, mempool, own templates | making-of (original), README.md:6-8; `src/impl/ltc/coin/` |
| Dash daemonless: P2P only, no RPC credentials, DML/LLMQ/ChainLocks/DIP-4 rebuilt, blocks accepted on mainnet, v24 rules from v0.2.11.1, `--coin-rpc` fallback | README.md:40-61; tag `v0.2.11.1` |
| Share version 3601 since 2026-11-13 00:00:00 UTC, flag day not vote, merged payout rule changed, several aux chains | README.md:321-327, 1005-1031; `src/impl/ltc/config_pool.hpp:79` (1794528000 = 2026-11-13T00:00:00Z); tag `v0.2.12.1` |
| Only v0.2.12.1+ on the LTC share chain; Python p2pool not | README.md:323-327 |
| Python p2pool-merged-v36 / p2pool-dash no longer maintained | README.md:38 |
| PPLNS exponential decay, half-life CHAIN_LENGTH/4, window 8640, 15 s share period (LTC) | `src/impl/ltc/share_tracker.hpp:2245`; `src/impl/ltc/config_pool.hpp:50-51` |
| Public nodes list | README.md:178-181, 872, 1639; live HTTP 200 on 2026-11-27 for all six hosts |
| Packages, macOS universal and 26.0+, SHA256SUMS, .asc from v0.2.7, key URL and fingerprint | README.md:400-438; release assets of `v0.2.12.16` |
| V37 is design and prototype stage, not production | README.md:211-215 |

## proof (N, generated)
| Claim | Source |
|---|---|
| Every figure in the page body | written by `tools/proof.py` from the nodes' public JSON (`/node_info`, `/fee`, `/local_stats`, `/global_stats`, `/recent_blocks`, `/recent_merged_blocks`) at the time given at the top of the page; with `--explorer` (off in the workflow) also each latest block's coinbase from insight.dash.org or litecoinspace.org |
| Miner addresses shown shortened (first 6 and last 4 characters); only c2pool's donation address in full | `tools/proof.py` `short_addr` |
| No pool wallet; coinbase order: miners, coin-required payments, donation output, OP_RETURN commitment | `src/impl/dash/coinbase_builder.hpp:18-31`; README.md (merged coinbase, donation output takes the rounding remainder, at least 1 satoshi) |
| Dash donation output script `76a91420cb…3c6188ac` (XdgF55wEHBRWwbuBniNYH4GvvaoYMgL84u); LTC donation P2SH MLhSmVQxMusLE3pjGFvp4unFckgjeD8LUA | README.md (merged coinbase); DONATE.md; `src/impl/ltc/config_pool.hpp:136` |
| Dash coinbase maturity 100 confirmations | Dash Core consensus (`COINBASE_MATURITY`) |
| Stratum ports 7913 / 7903, mirror on the same ports, login = payout address | operator, 2026-12-11; `/node_info` worker_port |

## nodes (N, generated)
| Claim | Source |
|---|---|
| Every figure in the page body | written by `tools/live.py` from each voidbind node's `/local_stats` and `/global_stats` at the time given at the top of the page |
| Nodes listed by their operators: name, share chain, stratum, page and date only, as the operator gave them; never read | `tools/nodes.json` "listed" |
| The voidbind nodes and their API paths (`/`, `/api/public`, `/api/pool-sg`, `/api/public-sg`) | operator, 2026-12-11; `tools/nodes.json`; read through dash.voidbind.com on 2026-12-11 |
| Pool fee 0%, dev fee 0% on the voidbind nodes | `/local_stats` `fee_percent`, `donation_percent` on each node, 2026-12-11 |
| Login: address, optional `.worker`, password x | c2pool README (stratum username `LcAddress.worker1`); v0.2.12.18 release note (logins parse as in p2pool) |
| Opt-in only; no peer addresses shown | user's decision, 2026-12-11 |

## block-time (N, generated)
| Claim | Source |
|---|---|
| Network and pool hashrate, miner part and total of the next block | `tools/live.py` from dash.voidbind.com `/global_stats` (`network_hashrate`, `pool_hash_rate`) and `/local_stats` (`block_value_miner`, `block_value`) |
| Dash block target 150 s, 576 blocks a day | Dash Core consensus (`nPowTargetSpacing` = 2.5 min) |
| Expected time = 150 s x network hashrate / hashrate | arithmetic |
| D9 1.77 TH/s at 2839 W; D7 1.286 TH/s at 3148 W | asicminervalue.com model pages, read 2026-12-11 |
| Window 4,320 shares, 20 s share target | c2pool `src/impl/dash/config_pool.hpp:41-42` |
| Coinbase spendable after 100 confirmations | Dash Core consensus (`COINBASE_MATURITY`) |

## check-payout (N)
| Claim | Source |
|---|---|
| Work with no usable payout address: 50% node owner, 50% donation by default | c2pool README, v0.2.12.18 release note (`--redistribute split`) |
| `/current_payouts`: each address and what the next block pays it | c2pool `src/impl/dash/dashboard_pplns.hpp:1-12`; read on both voidbind chains 2026-12-11 |
| Coinbase order in a c2pool-built block | `src/impl/dash/coinbase_builder.hpp:18-31` |
| insight.dash.org address page | https://insight.dash.org/insight/address/ (opened 2026-12-11) |

## pool-stats (N)
c2pool source: `frstrtr/c2pool` master at `1f9e0fcecd3c68181a53eba8f2b3d82253c7f718` (2026-12-16 09:54 +04). Paths are relative to the c2pool repository root. The number before each claim is the section of the page. The fr, ru, de and zh pages make the same claims with the same sources. Every cite was re-read at that commit on 2026-12-17.

| Claim | Source |
|---|---|
| 1.1: `/global_stats`: the whole pool as seen through the share chain, plus a count of this node's stratum sessions | src/core/http_session.cpp:731-732; src/core/web_server.cpp:4658 |
| 1.1: `/local_stats`: this node, its miners, its block template and the share-chain share counts | src/core/http_session.cpp:848-849; src/core/web_server.cpp:7724 |
| 1.1: `/connected_miners`: the payout addresses connected to this node's stratum | src/core/http_session.cpp:727-728; src/core/web_server.cpp:4383 |
| 1.1: `/stratum_stats`: per-worker stratum detail for this node | src/core/http_session.cpp:729-730; src/core/web_server.cpp:4401 |
| 1.1: These handlers are shared by the V36 binaries | src/core/http_session.cpp:719-732, 848-849 (routes to the shared MiningInterface in src/core/web_server.cpp) |
| 1.1: `c2pool-v37-xmr` answers `/global_stats`, `/local_stats` and `/connected_miners` with its own code first; its `/stratum_stats` falls through to the shared handler | src/core/http_session.cpp:704-708; src/c2pool/v37/xmr/xmr_web_dashboard.cpp:165-166, 176-179, 192 |
| 1.2: Fields `pool_nonstale_hash_rate` and `pool_hash_rate` in `/global_stats` | src/core/web_server.cpp:4753-4756 |
| 1.2: Estimated from the share chain, not from this node's miners, so it covers every node's miners; on Litecoin the hook reads a tracker snapshot | src/c2pool/main_ltc.cpp:6060-6087 |
| 1.2: The snapshot runs `get_pool_attempts_per_second` from the selected live head over `min(height − 1, 3600 / SHARE_PERIOD)` shares | src/impl/ltc/node.hpp:451, 470-475 |
| 1.2: Litecoin mainnet `SHARE_PERIOD` is 15 s, so the lookbehind is 240 shares, about one hour | src/impl/ltc/config_pool.hpp:50; arithmetic: 3600 / 15 = 240 |
| 1.2: Formula: work between the newest share and the share `dist − 1` back, divided by the timestamp difference; a span of 0 or less counts as 1 s | src/impl/ltc/share_tracker.hpp:1904-1942 |
| 1.2: `pool_nonstale_hash_rate = estimate`; `pool_hash_rate = estimate / (1 − pool_stale_prop)`, so the gross rate is the larger one when the stale proportion is above zero | src/core/web_server.cpp:4753-4756 |
| 1.2: On Litecoin the hook returns 0 when the snapshot is more than 600 s old; `/global_stats` keeps 0 for any value not above 0 | src/c2pool/main_ltc.cpp:6083-6085; src/core/web_server.cpp:4707-4710 |
| 1.3: `local_hashps` is this node's stratum work rate, wired to the stratum server's `get_total_hashrate` | src/core/web_server.cpp:7766-7769, 16000-16002 |
| 1.3: It adds up the work of every pseudoshare in a sliding window and divides by the window's length | src/core/stratum_server.cpp:1235-1244, 93-95 |
| 1.3: The work of a pseudoshare is difficulty × 2³² | src/core/stratum_server.cpp:3036, 3046; src/core/stratum_server.hpp:53 |
| 1.3: The window keeps at most 1,000 s | src/core/stratum_server.hpp:650-652 |
| 1.3: `local_hashps` is `null` when no stratum acceptor is wired; `0` is a real reading | src/core/web_server.cpp:7756-7769 |
| 1.3: `miner_hash_rates` / `miner_dead_hash_rates`: per stratum username, only sessions submitting now; a session counts when it has shared and is not silent | src/core/web_server.cpp:7746-7754; src/core/web_server.hpp:3571-3578 |
| 1.3: `pool.hashrate` in `/stratum_stats`: the sum of the per-session hashrates of submitting sessions | src/core/web_server.cpp:4438, 4564 |
| 1.3, 1.7: A session's hashrate is updated only when it submits a share (accepted, or stale), so it stays frozen when a rig stops | src/core/stratum_server.cpp:2776-2780, 3129-3133; src/core/web_server.hpp:3571-3577 |
| 1.3: `my_hash_rates_in_last_hour` is the sum of the current per-session hashrates, tagged `"from stratum worker hashrates"`, not an hourly average | src/core/web_server.cpp:8338-8355 |
| 1.4: `local_workers`: every stratum session on this node, silent ones included | src/core/web_server.cpp:4776-4781 |
| 1.4: `unique_miners`: distinct payout addresses with shares in the share-chain window, pool-wide (scope `sharechain-payout-addresses-pool-wide`) | src/core/web_server.cpp:4703, 4767-4775 |
| 1.4: `/connected_miners`: distinct usernames cut at the first dot, all sessions, no liveness filter | src/core/web_server.cpp:4383-4399 |
| 1.4: `pool.connections` and the sessions by state | src/core/web_server.cpp:4550-4556 |
| 1.4: `pool.workers`, `pool.unique_addresses`: distinct payout addresses of this node's sessions; the worker suffix is cut from the login at authorize | src/core/web_server.cpp:4442, 4557-4558; src/core/stratum_types.hpp:576-577; src/core/stratum_server.cpp:1923-1928 |
| 1.4: `workers` object: one entry per `ADDRESS.worker`, several connections folded together | src/core/web_server.cpp:4444-4447, 4467-4498 |
| 1.4: `stratum_sessions` in `/local_stats` and its keys | src/core/web_server.cpp:7853-7864 |
| 1.4: Silent: no accepted share for at least 15 minutes (900 s), raised to 6 expected share intervals at the session's own difficulty, capped at 7 days (604,800 s) | src/core/web_server.hpp:3545-3551, 3592-3594 (`kSilentCapSeconds` at 3593); src/core/web_server.cpp:12862-12891 |
| 1.4: The states hashing, standby and stalled | src/core/web_server.hpp:3561-3570 |
| 1.4: `/stratum_stats` masks miner IP addresses unless the request comes directly from the local machine | src/core/http_session.cpp:464-491, 729-730; src/core/web_server.cpp:4451-4456, 4513-4515 |
| 1.5: `stale_info` byte: `none` (0), `orphan` (253), `doa` (254) | src/impl/ltc/share_types.hpp:18-23 |
| 1.5: Orphans: own shares off the best chain that were not DOA; DOA: own dead-on-arrival shares off the chain | src/impl/ltc/stale_report.hpp:76-83 |
| 1.5: `pool_stale_prop` on Litecoin: `stales / (lookbehind + stales)` over `min(height, 3600 / SHARE_PERIOD)` shares from the live head; used when present; fallback `(orphan + dead) / total` | src/c2pool/main_ltc.cpp:6663-6664, 6785-6802; src/sharechain/pool_rate_head_select.hpp:143-157; src/core/web_server.cpp:4741-4742, 4732-4734 |
| 1.5: `shares` {`total`, `orphan`, `dead`}: share-chain-wide counts; on Litecoin over `min(height, CHAIN_LENGTH)` shares from the selected head; the tally cannot see an own share that was accepted and then lost the race for the head | src/core/web_server.cpp:7880-7894, 7896-7901; src/c2pool/main_ltc.cpp:6727-6729, 6781-6783 |
| 1.5: `efficiency` = `(total − orphan − dead) / total`, `null` with no shares | src/core/web_server.cpp:7914-7919 |
| 1.5: `my_share_counts_in_last_hour` / `my_stale_proportions_in_last_hour` come from the same share-chain-wide totals, not this node's shares or the last hour | src/core/web_server.cpp:8357-8372 |
| 1.5: `local_shares`, only on a coin that publishes it (the code names DASH), with `orphan_rate` | src/core/web_server.cpp:7896-7912 |
| 1.6: No endpoint returns an expected time to the next block; the dashboard computes `attempts_to_block / pool_hash_rate` (the gross rate) in the browser | web-static/dashboard.html:4373, 4394-4395; no such field in src/core/web_server.cpp |
| 1.6: `attempts_to_block` = network difficulty × 2³², capped at the largest signed 64-bit integer | src/core/web_server.cpp:8311-8325 (`std::numeric_limits<int64_t>::max()` at 8320) |
| 1.6: Blocks per 24 hours and the expected 24-hour payout derive from it | web-static/dashboard.html:4396-4398 |
| 1.7: Items 1–6 and 8 restate sections 1.2–1.6 with the sources above; the selected head is the verified best head when live, else the fastest live raw head | src/impl/ltc/node.hpp:442-445; src/sharechain/pool_rate_head_select.hpp:107-141 |
| 1.7: `network_hashrate` = network difficulty × 2³² / block interval, or a coin-supplied windowed value (the code's example is DASH) | src/core/web_server.cpp:4712-4729 |
| 1.8: The same code in release v0.2.12.20 | `git show v0.2.12.20:src/core/web_server.cpp`, lines 4785-4796, 8276-8285, 8455-8458, 8478-8487 |
| 1.8: `last_block`, `last_block_ts`: height and time of the highest found-block record of this node's own chain, any status; `0` and `null` with none | src/core/web_server.cpp:4790-4801; src/core/web_server.cpp:3941-3944 (own chain) |
| 1.8: `last_block_found`: time of the newest confirmed record of the node's own chain; pending, orphaned and stale skipped; `null` with none | src/core/web_server.cpp:8478-8481, 8501-8510 |
| 1.8: `fee`, `fee_percent`: the node-owner fee in percent; on Litecoin the `--fee` value once there is an address to pay it to (owner address, else the payout address), otherwise 0 | src/core/web_server.cpp:8300, 8307; src/core/web_server.hpp:1086-1090, 2834; src/c2pool/main_ltc.cpp:2726-2727, 6403-6406 |
| 1.8: `donation_percent`, `donation_proportion`: the same node-owner fee, in percent and as fee / 100 | src/core/web_server.cpp:8299, 8308 |
| 1.8: Author fee `--give-author`, 0.1% by default; no field of the shared handlers reports it | src/core/author_fee.hpp:19; `grep -n author src/core/web_server.cpp` finds no author-fee field (only the XMR lane's own dashboard has one, src/c2pool/v37/xmr/xmr_web_dashboard.cpp:294) |
| 1.8 (TODO block AFTER-MERGE, not published): replacement text for c2pool #2787 and #2788 | PR bodies of #2787 (head 671ab9b58e) and #2788 (head 0d931a8faf), both open on 2026-12-17; p2pool/p2pool `p2pool/web.py:180` at 53c438bb (`donation_proportion=wb.donation_percentage/100`); 0.1% → 66 (src/core/author_fee.hpp:23-30), 66 × 100 / 65535 = 0.1007095… |
| 2: Statuses for LTC, DASH, BTC, DGB, BCH and BIP-110 as the README states them | README.md:149-161 |
| 2: LTC + DOGE: `c2pool-ltc`, production, `stratum+tcp://ltc.voidbind.com:9327` | README.md:149, 23 |
| 2: Dash: `c2pool-dash`, production, daemonless; stratum 7913 and 7903 on dash.voidbind.com and 109.123.238.32 | README.md:150, 21-22, 33-34 |
| 2: Bitcoin: live on btc.voidbind.com, Namecoin merged mining in development; no public stratum listed, example binds 9334 | README.md:151, 1741, 19-23 |
| 2: DigiByte: live, mainnet only; no public stratum listed, example binds 9434 | README.md:152, 1785 |
| 2: Bitcoin Cash: live; no public stratum listed, example binds 9534 | README.md:153, 1825 |
| 2: BIP-110: experimental, live on bip110.voidbind.com, stratum 9336; block reward effectively zero today | README.md:154, 477, 492 |
| 2: V37: design and prototype stage, "Do not run it in production"; `c2pool-v37-btc` and `c2pool-v37-btc-dash` refuse every start | README.md:500, 558-561; src/c2pool/v37/main_v37_btc.cpp:11-17; src/c2pool/v37/main_v37_btc_dash.cpp:11-13 |
| 2: XMR: experimental; can run a pool on regtest, stagenet and testnet | README.md:155, 560-562; src/c2pool/CMakeLists.txt:990 (`EXPERIMENTAL`; this comment names only stagenet and regtest) |
| 2: XMR mainnet: refuses a start without `--follow-only` and every stratum, mining and relay input; needs `--i-understand-mainnet` (enforced in code) | src/c2pool/v37/xmr/pathb/pathb_mainnet_refusal.hpp:37, 46-55, 62-70; src/c2pool/v37/xmr/pathb/pathb_follow_only.hpp:165-168 |
| 2: XMR not built by the release workflow; the workflow packages btc, ltc, dgb, dash, bch and bip110 | README.md:155; .github/workflows/release.yml:87 (default coin list) |
| 2: "Live" = a public voidbind node runs the binary with no coin daemon, not a production-maturity claim; only LTC and Dash in production use | README.md:157-161 |
| 3: `SHARE_PERIOD` 15 s, `CHAIN_LENGTH` 8,640, `REAL_CHAIN_LENGTH` 8,640 | src/impl/ltc/config_pool.hpp:50-52; src/impl/ltc/params.hpp:63-65 |
| 3: Half-life `CHAIN_LENGTH / 4` = 2,160 shares | src/impl/ltc/share_tracker.hpp:2322-2323, 2351 |
| 3: 8,640 × 15 s = 129,600 s ≈ 36 h; 2,160 × 15 s = 32,400 s ≈ 9 h; the oldest share ≈ 1/16 | arithmetic from the constants above |
| 3: The comment next to `CHAIN_LENGTH` reads `24*60*60 / 10` | src/impl/ltc/config_pool.hpp:51 |
| 3: With V36 PPLNS the walk starts at the parent share and covers up to `real_chain_length` shares; without V36, flat weights | src/impl/ltc/share_check.hpp:1196, 1214-1218, 1223 |
| 3: PPLNS is refused only while the chain is shorter than the window and does not reach back to its first share | src/impl/ltc/share_check.hpp:1190-1204 (condition at 1200); src/sharechain/sharechain.hpp:390-401 (`get_last`) |
| 3: Each share's weight is multiplied by about `2^(−depth / half_life)`: the code applies `1 − ln 2 / half_life` per share of depth in 40-bit fixed point | src/impl/ltc/share_tracker.hpp:2320-2323, 2347-2352, 2393 |
| 3: Testnet 4 s and 400 shares | src/impl/ltc/config_pool.hpp:63-65 |

## verify-release (N)
c2pool source: `frstrtr/c2pool` master at `1f9e0fcecd3c68181a53eba8f2b3d82253c7f718` (2026-12-16 09:54 +04), and the GitHub release and tag `v0.2.12.20`, read on 2026-12-17. Paths are relative to the c2pool repository root. The fr, ru, de and zh pages make the same claims with the same sources. Every command on the page is copied from the file in its row; `git log v0.2.12.20 --oneline -1` fills in the README's `<tag>`.

| Claim | Source |
|---|---|
| 1: Packages per parent chain, `c2pool-<coin>-<version>-<platform>`, for ltc, btc, dgb, dash, bch and bip110 | README.md:181 |
| 1: The `v0.2.12.20` files: 30 packages (6 coins × .tar.gz, .dmg, macOS .zip, setup.exe, Windows .zip), plus `SHA256SUMS` and `SHA256SUMS.asc` | `gh release view v0.2.12.20 -R frstrtr/c2pool` asset list (32 assets), 2026-12-17 |
| 1: The release workflow writes `SHA256SUMS` with `sha256sum *` over the packages, not the binaries inside them | .github/workflows/release.yml:1145, 1158-1170 |
| 1: `SHA256SUMS.asc` from v0.2.7 on | README.md:197-198 |
| 1: The workflow creates a draft release; publishing is manual | .github/workflows/release.yml:37-39, 1183-1199 |
| 1: Three steps: key, signature, hashes; download the package and `SHA256SUMS` first | README.md:195-216, 50-52 |
| 2: Key at `https://github.com/frstrtr.gpg`, fingerprint `99556F8DE6AD66057A1A10EC50AB1379285EFE76`; import command | README.md:199-200, 203 |
| 3: `gpg --verify SHA256SUMS.asc SHA256SUMS` | README.md:204 |
| 3: The signature on `SHA256SUMS` for v0.2.12.20 names key `99556F8D…FE76` | `gpg --verify` of the release's SHA256SUMS.asc against SHA256SUMS with the key from github.com/frstrtr.gpg, 2026-12-17: GOODSIG, VALIDSIG 99556F8DE6AD66057A1A10EC50AB1379285EFE76 |
| 4: `sha256sum -c --ignore-missing SHA256SUMS` | README.md:207-211 |
| 4: macOS `shasum -a 256 c2pool-*-macos-*.dmg` | doc/build-macos.md:61-68 |
| 4: The Linux build guide has no verification section | doc/build-unix.md, whole file searched (verif, sha256, SHA256SUMS, gpg, signature, .asc, checksum, shasum) |
| 4: Windows `Get-FileHash c2pool-*-setup.exe -Algorithm SHA256` | README.md:213-215 |
| 4: Windows guide `Get-FileHash c2pool-*-windows-*.exe -Algorithm SHA256` | doc/build-windows.md:31-38 |
| 4: No Windows hash command for the portable `.zip` in the c2pool release docs; no Windows `gpg` step | README.md, doc/ and docs/ searched: `Get-FileHash` only at README.md:214 and doc/build-windows.md:36, no `certutil` |
| 4: The Windows guide names the installer `c2pool-VERSION-windows-x86_64-setup.exe` | doc/build-windows.md:5-6 |
| 5: README procedure: check the tag with `git log <tag> --oneline -1`, build it, compare the SHA256 | README.md:218-224 |
| 5.1: Clone and check out the release tag | README.md:241-242 |
| 5.1: Tag `v0.2.12.20` points to `7c45fffa7a1435fc86d35bc4a9840a795792684a`; the tag object `e11912361dab09fc89c0ec930f0346674d49da7d` is annotated and unsigned | `git ls-remote https://github.com/frstrtr/c2pool refs/tags/v0.2.12.20*` and `gh api repos/frstrtr/c2pool/git/tags/e11912361dab…` (verification reason `unsigned`), 2026-12-17 |
| 5.1: The XMR build guide gives `git tag -v` and `git verify-commit`; tags annotated but not signed, `no signature found`; take the commit id from a place you trust | docs/xmr-lane/BUILD-FROM-SOURCE.md:98-112 |
| 5.1 (TODO block AFTER-SIGNED-TAG, not published): `git tag -v v0.2.12.20` and the gpg line `Primary key fingerprint: 9955 6F8D E6AD 6605 7A1A  10EC 50AB 1379 285E FE76` | gpg output format for this key, seen in the SHA256SUMS.asc check above; for when tag v0.2.12.20 is signed with key 99556F8D |
| 5.1: The tagged commit 7c45fffa was committed by GitHub when a pull request was merged; a signature on it is GitHub's, not the maintainer key | `git cat-file -p 7c45fffa7a1435fc86d35bc4a9840a795792684a`: author frstrtr, committer GitHub (noreply address), `gpgsig` present; `gh api repos/frstrtr/c2pool/commits/7c45fffa…/pulls`: #2726, merged 2026-12-12, read 2026-12-17 |
| 5.1: Version string `git describe --tags --always --dirty`, generated at build time | cmake/GenerateVersionHeader.cmake:29-39; src/c2pool/CMakeLists.txt:90-120 |
| 5.1: Shallow or tag-less clone gives a different string; a modified tree adds `-dirty` | docs/xmr-lane/REPRODUCIBLE-BUILD.md:97-100 |
| 5.2: Linux build commands | README.md:233-247 |
| 5.2: One target per coin; `c2pool` is the LTC dev alias | README.md:2140-2149, 252-253 |
| 5.2: Dash BLS build commands, `bls=dashbls` in the release packages, `DASH_REF` `v23.1.7` | README.md:301-316, 320-322, 335-337; scripts/build_dashbls.sh:31 |
| 5.2: The DGB release package is built with `-DAUX_DOGE=ON`; no README command for it | .github/workflows/release.yml:199-202; README.md:2146 (and 152, 1810: no command) |
| 5.2: See doc/build-macos.md and doc/build-windows.md; neither checks out a tag; the Windows guide builds `c2pool` | README.md:341; doc/build-macos.md:140-145; doc/build-windows.md:94-105 |
| 6: README quote on exact binary reproducibility | README.md:226-227 |
| 6: The README's check is to build the tag and compare SHA256 | README.md:218-224 (section "Reproducible builds") |
| 6: A build-file comment says the path remapping makes two builds of one commit byte-identical wherever they were checked out | cmake/ReproducibleBuild.cmake:8-9 |
| 6: No result in the repository shows a release package, or the binary in it, rebuilt to the same bytes | repository-wide search for "reproducib" at 1f9e0fce: the only measured rebuild is the XMR node (docs/xmr-lane/REPRODUCIBLE-BUILD.md:8-11) |
| 6: release.yml at 1f9e0fce vs tag v0.2.12.20: one commit, a7116a661 (#2592): comments (27-35, 323-331), macOS fallback runner `macos-14` → `macos-26` (343, 610), and the "Check out .github/actions (for the Prune step)" step (1203-1215) after SHA256SUMS is written. Every cited line has the same content at the tag: lines 37-275 sit 2 lines earlier there, lines 691-1170 6 lines earlier | `git diff v0.2.12.20 1f9e0fce -- .github/workflows/release.yml`; `git log v0.2.12.20..1f9e0fce -- .github/workflows/release.yml` |
| 6: Conan profile from `ci/conan/` and `conan.lock` | .github/workflows/release.yml:170-174, 920; docs/ci-macos.md:33 |
| 6: Path remapping for GCC and Clang, on by default, not MSVC; macOS release job checks for build-host paths | cmake/ReproducibleBuild.cmake:1-9, 21-25; docs/ci-macos.md:61-70 |
| 6: In a git checkout the version string depends only on the commit, its tags and a modified tree | cmake/GenerateVersionHeader.cmake:29-39 (without .git: 41-53) |
| 6: dashbls from the dash tag pinned in `scripts/build_dashbls.sh` | README.md:335-337 |
| 6: Linux on self-hosted `c2pool-build` unless forced to GitHub-hosted; apt only on GitHub-hosted; macOS on one self-hosted Apple Silicon host | .github/workflows/release.yml:83, 118-125; docs/ci-macos.md:3-10 |
| 6: Linux package copies the linked shared libraries, other than the C library, libstdc++ and libgcc_s, into `lib/` | .github/workflows/release.yml:249-258 |
| 6: Strip and `tar czf`; macOS ad hoc re-signing, not Developer ID; Windows `.zip` with `Compress-Archive` | .github/workflows/release.yml:247-248, 274-275, 691-711, 1053; docs/ci-macos.md:89-103 |
| 6: Inno Setup downloaded when missing; the installer bundles the runner's `vc_redist.x64.exe` when there is one | .github/workflows/release.yml:1094-1106, 1123-1131; installer/windows/c2pool-setup.iss:39-46 |
| 6: README build: no `ci/conan/` profile, no lockfile; README and macOS guide use Homebrew; the release macOS build links no Homebrew library | README.md:244, 280; doc/build-macos.md:122; .github/workflows/release.yml:170-174; docs/ci-macos.md:38-43 |
| 6: XMR: two clean builds on one host gave the same SHA256; not claimed across hosts; what an outsider must match; not built by the release workflow | docs/xmr-lane/REPRODUCIBLE-BUILD.md:8-11, 13-14, 95-119, 142-143 |
| 6: v0.2.12.20 has no XMR package | release asset list above |
| 7: The items not found in the source | the searches in the rows above |

## hive-os (N)
| Claim | Source |
|---|---|
| Wallets and Flight Sheets tabs; Coin, Wallet, Pool, Configure in miner, Miner, Show all; Setup miner config: Pool URL, Wallet and worker template, Pass, Apply changes, Create Flight Sheet; %WAL% and %WORKER_NAME% | https://hiveon.com/knowledge-base/guides/how_to_start_mine_in_Hive_OS/ (read 2026-12-11) |

## forks (N)
| Claim | Source |
|---|---|
| 24 direct forks, created, last push, licence | GitHub API: `search/repositories` (`c2pool fork:only`; forks_count of frstrtr/c2pool = 24), read 2026-12-11 |
| c2pool licence AGPL-3.0 today | GitHub licence detection on frstrtr/c2pool, 2026-12-11 |
| Mercatura-P2Pool: coin MCA, derived from C2Pool V36 at 1b70becb08, not a production release, LICENSE and NOTICE, AGPL-3.0, last push 2026-12-11 | its README, LICENSE and NOTICE on GitHub; GitHub search API, 2026-12-11 |

## references (C)
| Claim | Source |
|---|---|
| Link states | checked with curl -L on 2026-11-27. 418/403 answers are bot blocks; those links are kept. |
| Authors named only where the URL or file name carries them (Zamyatin) | link URLs |
| TU Wien thesis: "Merged mining: analysis of effects and implications", Zamyatin, Alexei, 2017, thesis; DOI 10.34726/hss.2017.41136 | https://repositum.tuwien.at/handle/20.500.12708/5239 (record metadata, 2026-11-28) |
| popeller.io answered 503 on 2026-11-27 and 2026-11-28; down for maintenance | HTTP check; the 503 page reads "Down for maintenance" |
| SegWit done; Taproot soft fork required; P2TR payout not supported (20-byte payout hash); MWEB carried forward, empty extension block | `src/impl/ltc/params.hpp:51`; README.md:913-916, 949-954; `src/impl/ltc/coin/mweb_builder.hpp:6-12` |

## making-of-c2pool (H with C notes)
| Note | Source |
|---|---|
| mk-u00 overview of chains today | README.md:6-11, 189-203 |
| mk-u40 ratchet complete, 3601 flag day, peers below 3601 disconnected | README.md:321-327, 1005-1031 |
| mk-u74 2160 shares ≈ 9 h at 15 s (LTC); 18 h at 30 s (BTC) | `src/impl/ltc/share_tracker.hpp:2245`; `src/impl/ltc/config_pool.hpp:50-51`; `src/impl/btc/config_pool.hpp:53` |
| mk-u96 LTC share period 15 s | `src/impl/ltc/config_pool.hpp:50` |
| mk-u97 emergency rule: 20 share periods, doubling per 10 periods, linear interpolation, then ±10% clamp | `src/impl/ltc/share_tracker.hpp:2013-2047, 2050-2075` |
| mk-113 luck sentence corrected (found ÷ expected); mk-u113 effort model since v0.2.12.9 | `src/core/pool_luck.hpp:17-22`; README.md:28 (v0.2.12.9) |
| mk-118 "on our LAN" → "only between our test machines" (privacy rule) | editorial |
| mk-u125 `ui/c2pool-qt`, `ui/c2wallet-qt`, offline signer with no network code | `ui/`; README.md:142-143 |
| mk-u126 DGB live daemonless mainnet, standalone Scrypt parent, no testnet | README.md:194, 205 |
| mk-u127 Python p2pool off the LTC chain since 3601 | README.md:321-327 |
| mk-128 V37 box reworded: credit by target met; V37 design/prototype stage | README.md:211-215; paper §5 |
| mk-80 "contiguous std::deque" → std::deque (not contiguous) | `src/impl/ltc/share_tracker.hpp:331` (`std::deque<PPLNSEntry> m_entries`) |
| mk-87 the CHECKMULTISIG dummy is supplied by the spender; NULLDUMMY requires it empty | BIP 147 |
| mk-101 HogEx = "Hogwarts Express", the MWEB integration transaction | LIP-0003 (litecoin-project/lips, lip-0003.mediawiki:199) |
| mk-124 Litecoin retargets every 2016 blocks; Dogecoin at every block since DigiShield | `src/impl/ltc/coin/header_chain.hpp:186-189`; `src/impl/doge/coin/chain_params.hpp:6-30` |
| mk-u96 a ±10% clamp doubles the target in ≈ 7.3 shares and triples it in ≈ 11.5; the original "23 shares" is kept as written | arithmetic: ln 2 / ln 1.1, ln 3 / ln 1.1 |
| mk-u74 names both chains (LTC, BTC) | as above |
| wm-05 weights decide approval (contradiction with wm-upd removed) | editorial |
| mk-u93 1 MH/s on 90 GH/s at 15 s per share ≈ 15.6 days per share | arithmetic; `src/impl/ltc/config_pool.hpp:50` |
| Everything else (GENTX counts, timings, test topology, 12 address cases, OOM figures) | **H**: the original authors' June 2026 account, not re-verified |

## luck (K + N)
| Claim | Source |
|---|---|
| Folklore sections | **K** as published |
| lk-30 reworded: overshoot is not paid; a pool paying by it would overpay one hash | consistency with real-difficulty rd-19 |
| Pr[R ≥ r] = 1/r; median 2 | standard result: for a uniform hash below target T, Pr[hash ≤ T/r] = 1/r |
| "lonely tower at block ~1,450, R ≈ 7,000" | **H**: from the original chart data, not re-verified |
| Dashboard model: Poisson, λ = H/(D·2^32), effort = ∫λ dt, per-block luck 100/effort never averaged, ~450% with 30 blocks, period luck k/Σeffort with exact Poisson 95% interval | `src/core/pool_luck.hpp:7-22` |
| Exp(1): mean 1, median 0.69 | `web-static/dashboard.html:8833-8835` |
| Gross rate H = nonstale/(1 − stale_prop); sampled once a minute; partial coverage handling | `src/core/pool_luck.hpp:24-41` |
| Rounds from previous main-chain block; orphan never ends a round | `src/core/pool_luck.hpp:43-45` |
| Tags ⚡ < 1/3, ⚡⚡ < 0.1, 🐢 > 2, 🐢🐢 > 3 | `web-static/dashboard.html:8854` |
| Display only | `src/core/pool_luck.hpp:4-5` |

## real-difficulty (C)
| Claim | Source |
|---|---|
| nBits = 1-byte exponent + 3-byte mantissa; target = m·2^(8(e−3)) | Bitcoin Core `src/arith_uint256.cpp` SetCompact; c2pool `SetCompact` use `src/impl/ltc/coin/header_chain.hpp:211` |
| Genesis nBits 0x1d00ffff → 0xffff·2^208, difficulty-1 target | Bitcoin genesis header; `POW_LIMIT` check in the difficulty-adjustment code test (below) |
| ≈ D·2^32 hashes per block | 2^256 / (0xffff·2^208 / D) ≈ D·2^32 |
| PoW function table | README.md:189-197, 205-207 |
| Best share is an achieved difficulty | `web-static/dashboard.html:3896-3903` |
| Charts | **K** images from `gh-pages` `img/`, provenance as stated by the original authors |
| V37 box last paragraph aligned with paper §5 and §8 (count hashes at the lower target; overshoot not needed) | paper §5, §8 (frstrtr.github.io/c2pool, `gh-pages` @ `9d2e6c7`) |

## difficulty-adjustment (C)
| Claim | Source |
|---|---|
| Retarget uses nTime of last and of the block 2015 earlier | Bitcoin Core `src/pow.cpp:40-46, 55` |
| Clamp [T/4, 4T] | `src/pow.cpp:56-59` |
| new target = old · actual / T; capped at pow limit | `src/pow.cpp:77-78` (+ cap below) |
| MTP = median of 11; not a header field | `src/chain.h:276-281` |
| time-too-old rule | `src/validation.cpp:4183-4184` |
| BIP 113 locktime uses MTP | `src/validation.cpp:4224-4233` |
| Code example reproduces nBits 0x1d00d86a at height 32,256 (difficulty ≈ 1.18) | run locally with timestamps 1261130161 (block 30240) and 1262152739 (block 32255). Timestamps and the result match block data (blocks 30,240, 32,255 and 32,256). |
| MTP RPC example | **K** original code, correct as written |
| LTC 2.5 min, 3.5 days, 2016 blocks, full-interval lookback after the first period (Art Forz) | c2pool `src/impl/ltc/coin/header_chain.hpp:184-189, 276-291` |
| DOGE 4 h window (240 blocks) to 145,000, DigiShield from 145,000, AuxPoW from 371,337 | c2pool `src/impl/doge/coin/chain_params.hpp:6-37`; `src/impl/doge/coin/template_builder.hpp:183-198` |
| Share target from pool rate and share period; ±10% clamp; emergency rule | c2pool `src/impl/ltc/share_tracker.hpp:1975-2075`; `config_pool.hpp:50`; `src/impl/btc/config_pool.hpp:53` |
| da-25 ASERT walks no window but still depends on the latest timestamp | aserti3-2d definition |
| BCH uses an absolute schedule (ASERT) since November 2020 | c2pool `src/impl/bch/config_pool.hpp:27`; aserti3-2d upgrade of 15 November 2020 |

## taproot-coinbase (K + C + N)
| Claim | Source |
|---|---|
| Body sections | **K** as published, light fixes: x-only key `OP_1 <32 bytes>` (BIP 341), empty scriptSig reason |
| tr-41u output key public from mining; internal key and unused leaves private; MuSig2 | BIP 341, BIP 327 |
| tr-49u no addresses at protocol level; unspendable outputs valid | consensus: outputs carry scripts, not addresses |
| tr-c3 Taproot soft fork required | `src/impl/ltc/params.hpp:51` |
| tr-c3 P2TR/P2WSH LTC address cannot be carried by a V36 share (20-byte hash); payout redistributed; dashboard text | README.md:949-954 |
| tr-c3 DOGE payout from the LTC key (P2PKH/P2WPKH → P2PKH, P2SH → P2SH) unless an explicit DOGE address is given | README.md:913-925; `src/impl/ltc/share_check.hpp:850-895` |
| tr-61 owed-ledger remedy withdrawn; §9 withdrawn; no revised §9 | paper errata (frstrtr.github.io/c2pool); `src/sharechain/v37/PURPLE-PAPER.md:8, 56-58` |

## weighted-multisig (C)
| Claim | Source |
|---|---|
| OP_CHECKMULTISIG / OP_CHECKSIGADD count one per signature | BIP 342; Bitcoin script semantics |
| Weighted-sum script with A=5, B=3, C=2, threshold 6 | hand-checked stack trace (witness sig_C sig_B sig_A, Alice on top; OP_SWAP brings each next signature up). Checked against `src/script/interpreter.cpp` (v28.1) for all 8 signer sets: only A+B, A+C and A+B+C pass; each run ends on one stack element. |
| Empty signature → false; invalid non-empty → fail (BIP 342 consensus in tapscript; NULLFAIL policy for P2WSH) | BIP 342; Bitcoin Core policy `SCRIPT_VERIFY_NULLFAIL` |
| Box: p2pool/c2pool coinbase pays miners directly; no pooled funds; §15 Incentive | p2pool design; paper §15 |

## bitcoin-leveldb (C, rewritten)
| Claim | Source |
|---|---|
| Original text came from Bitcoin Stack Exchange answer 29418 (Pieter Wuille, CC BY-SA 4.0); the parser derived from answer 123610 (CC BY-SA 4.0) | https://bitcoin.stackexchange.com/a/29418 and https://bitcoin.stackexchange.com/questions/28168 (Stack Exchange API; text similarity 0.62, opening paragraphs verbatim) |
| Block index keys b, f, l, R, F | `src/node/blockstorage.cpp:44-48` |
| txindex in its own DB since 0.17 | Bitcoin Core 0.17.0 release notes, lines 27, 351-354 |
| Chainstate keys C, B, H (and legacy c) | `src/txdb.cpp:22-26` |
| Chainstate obfuscated; key `\000obfuscate_key` (serialized with length byte 0x0e) | `src/validation.cpp:1975`; `src/dbwrapper.cpp:258-269, 323` |
| Record layout: varints (version, height, status, nTx, file, data pos, undo pos) then header | `src/chain.h:377-397` |
| VARINT read/write | `src/serialize.h:388-389, 432-443`; code tested: round-trip 0…10^9, 128 → 80 00, 65535 → 82 fe 7f |
| Parser output on the block-80,000 record (height, nTx 2, bits 0x1b5bede6, hash 000000000043a8c0…93baf6 recomputed from the header) | run locally |
| blk*.dat: magic, size, block; XOR with `blocks/xor.dat` from 28.0, only on a fresh blocks dir; `-blocksxor` | `doc/release-notes/release-notes-28.0.md:269-271`; `src/node/blockstorage.cpp:1148-1173` |
| Charts made by reading blk00000.dat | **H**: provenance as stated by the original authors |

## purple-paper (N)
| Claim | Source |
|---|---|
| Canonical copy, MIT, © frstrtr | frstrtr.github.io/c2pool/ (`gh-pages` @ 9d2e6c7) |
| Errata text and section summaries | frstrtr.github.io/c2pool (`gh-pages` @ `9d2e6c7`) |
| No revised §9 published | `src/sharechain/v37/PURPLE-PAPER.md:8, 56-58`, last commit 3a413d581 (2026-10-04) |
| §4/§6 window is not the current Monero lane | README.md:236-241 (Path B); paper §4 |

## monero-ccs (N)
| Claim | Source |
|---|---|
| Gist title, date 2026-09-19 19:25Z, summary line | https://gist.github.com/SChernykh/636eca0b73181277ea85401b6b1e24ba (GitHub gist API: created_at), `c2pool-payout-review.md:1-5` |
| SChernykh is the author of Monero's P2Pool | `docs/xmr-lane/PROVENANCE.md:143-144` (c2pool tree) |
| MR !699 title, opened 2026-09-25T06:30:41Z, closed 2026-10-04T13:37:01Z | https://repo.getmonero.org/monero-project/ccs-proposals/-/merge_requests/699 (GitLab API: created_at, closed_at) |
| Closing comment verbatim | https://repo.getmonero.org/monero-project/ccs-proposals/-/merge_requests/699#note_37517 |
| Gist comments: times, authors, quoted sentences | GitHub gist comments API (ids 6394929, 6402841, 6405381, 6406006, 6406115, 6406130) |
| 3.94×, 0.47 of 0.6 instead of 0.12; anchor 61 heights; hopper 1.312 vs 1.000 | comment 6406006 |
| IRC discussion 2026-10-03 | https://libera.monerologs.net/monero-community/20261003 |
| Status line | README.md:290-292 (verbatim) |
| Monero lane quote | README.md:197, 283-289 |

## faq (N)
c2pool source: `frstrtr/c2pool` master @ `32ea6708df321ea4690033f0025e6d53425eb0e1` (2026-12-14). README lines for LTC and DOGE are at PR #2754 head `bfa39f6c813deba1e71c54922656d7744c27aee4`. Paths are under `src/` unless they start with README.

| Claim | Source |
|---|---|
| LTC/DOGE: template nodes, not SPV; headers from checkpoints 3,088,000 / 6,160,000; template checks (CheckTransaction, finality, CheckTxInputs, Core v27.2 interpreter under next-block flags); unknown inputs never selected; DOGE no witness, no BIP68 | README.md:780-789 (#2754) |
| LTC UTXO view partial by default, `--ltc-utxo-full`; DOGE full set from genesis | README.md:791 (#2754) |
| Footprint 14 Dec 2026: DOGE UTXO 13.0 GiB, LTC UTXO 3.0 GiB, headers 0.9 GiB, 2.8 GiB resident | README.md:793 (#2754) |
| BTC: headers from genesis; partial UTXO view; mempool | impl/btc/coin/header_chain.hpp:229; c2pool/main_btc.cpp:745, 768; impl/btc/coin/mempool.hpp |
| BIP-110: headers from genesis or fork root; UTXO view; mempool | impl/bip110/coin/header_chain.hpp:261; c2pool/main_bip110.cpp:348-349; impl/bip110/coin/mempool.hpp |
| BCH: headers in LevelDB from pinned block; no UTXO view; template carries the coinbase only | impl/bch/coin/embedded_daemon.hpp:112-113; impl/bch/coin/mempool.hpp |
| DGB: headers of five algorithms from checkpoint; UTXO view from blocks since start; mempool; coinbase-only template by default | c2pool/main_dgb.cpp:201, 515, 564-573; impl/dgb/coin/mempool.hpp |
| LTC→DOGE address rule; P2SH passed with warning | README.md:956-1060 (#2754) |
| BTC→NMC: only with `--merged`; login-named address, else P2PKH as is, P2WPKH→P2PKH, P2SH to owner and donation | c2pool/main_btc.cpp:781-786; impl/btc/coin/merged_backend.hpp:51-58 |
| DGB→DOGE: `-DAUX_DOGE=ON` in release builds; explicit merged address, else P2WPKH→P2PKH, P2PKH/P2SH as is, P2WSH/P2TR not converted | .github/workflows/release.yml:201, 425, 958; impl/dgb/share_check.hpp:1013-1021 |
| No merged mining on DASH, BCH, BIP-110 | README.md:196, 199, 200; c2pool/main_bip110.cpp:743 |
| Window start: share version 36 at the finding share's parent, CHAIN_LENGTH shares; older versions at the parent's parent, min(height, CHAIN_LENGTH) − 1 shares | impl/ltc/share_check.hpp:1181-1185, 1214-1230; impl/btc/share_check.hpp:1163, 1172-1178; impl/bch/share_check.hpp:1177, 1208; impl/bip110/pool/share_check.hpp:1059, 1068-1074; impl/dgb/share_check.hpp:2436, 2443-2447; impl/dash/pplns_v36.hpp:19-21; impl/dash/mint_runloop.hpp:302-310 (c2pool 32ea6708d) |
| LTC PPLNS v36: 8,640 shares, 15 s, weight (1 − ln2/2160)^d, no work cap, no finder fee, rest to donation | impl/ltc/config_pool.hpp:50-52; impl/ltc/share_check.hpp:1157-1300; impl/ltc/share_tracker.hpp:2315-2347; README.md:816 (#2754) |
| BTC: AutoRatchet state; 8,640 shares, 30 s; V35 flat, cap SPREAD 3, 0.5% finder; V36 half-life 2,160, no cap, rest to donation | c2pool/main_btc.cpp:2131-2135; impl/btc/config_pool.hpp:53-55; impl/btc/share_check.hpp:1036-1040, 1164-1166, 1230-1255; impl/btc/share_tracker.hpp:206 |
| BIP-110: always V36; 8,640 shares, 30 s; half-life 2,160; no weight cap; amounts subsidy x weight / total, no finder fee; rest to donation (at least 1 sat) | c2pool/main_bip110.cpp:712; impl/bip110/params.hpp:119-122; impl/bip110/pool/share_tracker.hpp:176; consensus path impl/bip110/pool/share_check.hpp:1057-1064, 1126-1129, 1142-1147; reported by share_tracker.hpp:2094-2140 |
| BCH: makes v35, signals v36; 4,320 shares, 60 s; flat; cap SPREAD 3; 0.5% finder; rest to donation | impl/bch/config_pool.hpp:66, 82, 89-90; impl/bch/pool_entrypoint.hpp:462-463; impl/bch/share_tracker.hpp:1526-1531; impl/bch/share_check.hpp:985-991, 1018-1020 |
| DGB: V35 (V36 with `--v36-ratchet`); 2,880 shares, 15 s; flat; cap SPREAD 24; 0.5% finder; rest to donation | c2pool/main_dgb.cpp:197; impl/dgb/config_pool.hpp:37, 55-57; impl/dgb/share_check.hpp:2454-2456; impl/dgb/coin/pplns_payout_split.hpp:17-25 |
| /local_stats `shares` and efficiency are share-chain-wide (stale_info 253/254); per-miner DOA hash rate shown | core/web_server.cpp:7733-7735, 7860-7900; core/sharechain_dashboard_views.hpp:452-502 |
| LTC/DOGE pinned checkpoints; DOGE UTXO hash schedule | README.md:780-782 (#2754) |
| BTC: no mainnet checkpoint | impl/btc/coin/header_chain.hpp:229 |
| BIP-110: root 961640, required 961641 and 963648, other hash refused, below root trusted | c2pool/main_bip110.cpp:282-285; impl/bip110/coin/header_chain.hpp:205-218, 970-973 |
| BCH: block 955,700 pinned, only root; ASERT anchor 661647 | impl/bch/coin/bchn_anchor_record.hpp:27-49; impl/bch/coin/embedded_daemon.hpp:358-359; impl/bch/coin/header_chain.hpp:160-173; impl/bch/coin/asert.hpp:60-61 |
| DGB: 150 headers 24,155,880–24,156,029; fork below refused; their PoW not re-checked | impl/dgb/coin/dgb_checkpoint.hpp:3-12, 30-34 |
| DASH: header chain X11 + DGW v3 from pinned checkpoint; full UTXO set from pinned snapshot, connect/undo; mempool; own template with masternode payee and subsidy split | impl/dash/coin/header_chain.hpp:4-19; impl/dash/coin/utxo_snapshot_import.hpp:4-35; impl/dash/coin/utxo_lane.hpp:16-23; impl/dash/coin/mempool.hpp:4-20; impl/dash/coin/embedded_gbt.hpp:4-11 |
| DASH template checks: fee from UTXO view; live coin or selected parent; maturity 100; sigops below 40,000; no InstantSend conflict; IsFinalTx; Dash Core interpreter under next-block flags, package dropped on one failure; on by default, `--embedded-fold-checkscripts=false` | impl/dash/coin/mempool.hpp:3864-3893, 4048, 4241-4270, 4350; impl/dash/CMakeLists.txt:115-147; impl/dash/coin/vendor/dashscript/c2pool_scriptcheck.cpp:91-110; impl/dash/coin/checkscripts_policy.hpp:4-15, 33-39 |
| DASH: no merged mining; shares with merged fields refused | impl/dash/share_precheck.hpp:273-279; README.md:196 |
| DASH chains: p2pool-dash v16 and `--net dash-v36` v36; 4,320 shares, 20 s, SPREAD 10 | impl/dash/config_pool.hpp:39-45, 340-365; impl/dash/share_check.hpp:302-316 |
| DASH v16: flat, cap block-target attempts x SPREAD, 1/50 to finder of the miners' part (subsidy minus masternode, platform, superblock outputs), rest to donation | impl/dash/share_check.hpp:19-26, 924-1025 |
| DASH v36: 2^(-depth/1080), no cap, no finder fee, rest to donation (at least 1 sat) | impl/dash/pplns_v36.hpp:15-21, 95-100, 213-304 |
| DASH `local_shares`: own shares since start, on chain at least 3 deep, orphan, pending, orphan rate; dashboard shows local DOA | core/web_server.cpp:7878-7892; impl/dash/local_mint_ledger.hpp:110-123; web-static/dashboard.html:2226, 2301, 4453-4462 |
| DASH pins: header 2563800 with full header, X11 checked, parent below refused; masternode list 3,005 with digest, position checked at 2563800; UTXO snapshot digest at 2564044 (4,531,254 coins, MuHash, hash_serialized_2, part sha256), `--embedded-utxo-snapshot`, base must match header chain; cold start up to 40,000 blocks past, `--embedded-mn-bridge-max` | impl/dash/coin/header_chain.hpp:131-156, 369-385, 1264-1269; impl/dash/coin/mn_checkpoint.hpp:630-635; impl/dash/coin/mn_checkpoint_lane.hpp:360-364, 1941-1967; impl/dash/coin/utxo_lane.hpp:632-646; c2pool/main_dash.cpp:303-310 |

## connect (N)
c2pool source: `frstrtr/c2pool` master @ `32ea6708df321ea4690033f0025e6d53425eb0e1` (2026-12-14). Paths are under `src/` unless they start with `test/`. Live values were read on 14 December 2026, 15:10-15:30 +04: `/node_info` (`p2p_port`, `worker_port`, `external_ip`) and `/peer_versions` of each voidbind node, a TCP connect to each listed port from outside, and the running command line of each node.

| Claim | Source |
|---|---|
| IDENTIFIER names a network and PREFIX is an independent constant; `--network-id` with `--prefix` joins a custom chain | c2pool/main_btc.cpp:213-218 |
| PREFIX namespaces the share-chain P2P framing | c2pool/main_bch.cpp:772-774 |
| `--network-id` / `--prefix` exist in the LTC, BTC and DASH binaries | c2pool/main_ltc.cpp:1858, 1864; c2pool/main_btc.cpp:481, 485; c2pool/main_dash.cpp:13938, 13944 |
| LTC: binary `c2pool-ltc`; IDENTIFIER e037d5b8c6923410, PREFIX 7208c1a53ef629b0 (one pair for V35 and V36); P2P 9326; stratum 9327 | c2pool/CMakeLists.txt:181; impl/ltc/config_pool.hpp:157, 161, 37; impl/ltc/params.hpp:56 |
| LTC: share version 36, 3601 from 1794528000 (13 Nov 2026 00:00 UTC) | impl/ltc/share.hpp:197, 144; impl/ltc/config_pool.hpp:79; impl/ltc/share_check.hpp:1042-1045 |
| LTC: compiled seeds include `ltc.voidbind.com` and `109.123.238.32`, dialled at 9326 | impl/ltc/config_pool.hpp:245-246; impl/ltc/config_pool.cpp:50 |
| LTC: values "must match frstrtr/p2pool-merged-v36"; no test pins them | impl/ltc/config_pool.hpp:35, 37; impl/ltc/params.hpp:5 |
| DASH p2pool-dash chain: binary `c2pool-dash` with no `--net`; IDENTIFIER 7242ef345e1bed6b, PREFIX 3b3e1286f446b891; P2P 8999; share version 16 only | c2pool/CMakeLists.txt:367; impl/dash/config_pool.hpp:142-143, 35, 341, 256-258; impl/dash/share_check.hpp:313-321 |
| DASH: values from frstrtr/p2pool-dash `networks/dash.py`; test `DashConformanceNetworkParams.MainnetMatchesP2poolDashOracle` | impl/dash/config_pool.hpp:6, 130; test/test_dash_conformance.cpp:1377, 1390-1391 |
| BTC: binary `c2pool-btc`; IDENTIFIER fc70035c7a81bc6f, PREFIX 2472ef181efcd37b; P2P 9333 | c2pool/CMakeLists.txt:209; impl/btc/config_pool.hpp:122, 117, 40 |
| BTC: makes 35 until the chain votes 36 in | c2pool/main_btc.cpp:2136, 2173-2175; impl/btc/auto_ratchet.hpp:15 |
| BTC: test `BTC_g01_share_format.IsolationPrimitivesMatchBaseline` against the golden fixture from p2pool-btc-jtoomim @ ece15b03fc23 | impl/btc/test/g01_share_format_parity_test.cpp:12, 34-35, 43-46 |
| BIP-110: binary `c2pool-bip110` with `--bip110-sharechain` (off by default); IDENTIFIER b1101100b1a4e2bd, PREFIX e2bdb1101100b1a4; P2P 9337; worker 9336; share version 36 only | c2pool/CMakeLists.txt:437; c2pool/main_bip110.cpp:3059, 178-182; impl/bip110/params.hpp:111-114, 220; impl/bip110/pool/share.hpp:73, 181 |
| BIP-110: values are BIP-110-native, distinct from every other lane; compiled seed `bip110.voidbind.com:9337` | impl/bip110/params.hpp:96-97; impl/bip110/pool/config_pool.hpp:142 |
| BCH: binary `c2pool-bch`; IDENTIFIER b826c0a51ddc2d2b, PREFIX ac9a8fda9a911bce; P2P 9349; makes 35, ratchets to 36 | c2pool/CMakeLists.txt:309; impl/bch/config_pool.hpp:178, 177, 65, 80-82 |
| BCH: test against frstrtr/p2poolBCH @ 6603b79 `p2pool/networks/bitcoincash.py`; same bytes in the p2pool-merged-v36 BCH network | impl/bch/test/g0_canonical_pin_test.cpp:13-16, 26-28, 79-80, 113 |
| DGB: binary `c2pool-dgb`; IDENTIFIER 4b62545b1a631afe, PREFIX 1c0553f23ebfcffe; P2P 5024; makes 35, 36 only with `--v36-ratchet`; refuses below 35 | c2pool/CMakeLists.txt:264; impl/dgb/config_pool.hpp:131, 129, 36; c2pool/main_dgb.cpp:1780-1795, 3527; impl/dgb/share.hpp:293-297 |
| DGB: test `G1OracleByteParity.IsolationPrimitivesPrefixIdentifier` against the python p2pool DGB network values | impl/dgb/test/g1_oracle_byte_parity_test.cpp:57-58, 87-92 |
| Live voidbind P2P ports: LTC 9326, DASH p2pool-dash 8999, BTC 9333, BIP-110 9337, DGB 9435 (`--sharechain-port 9435`), BCH 9349 not reachable from outside | `/node_info` `p2p_port`; TCP connect; node command lines |
| Live stratum: LTC `voidbind.com:9327` (`external_ip` voidbind.com), DASH 7903, BTC 9334, BIP-110 `158.220.92.171:9336` (`external_ip`), BCH 9534, DGB 9434; the 109.123.238.32 Dash node runs the p2pool-dash chain on 8999 / 7903 | `/node_info` `worker_port`, `external_ip`; TCP connect; node command lines |
| Peers on 14 Dec 2026 ~15:25 +04: LTC 3 × c2pool; DASH p2pool-dash 3 × c2pool, 1 × dash-v1.0.6-2, 1 unknown; BTC 7 × 16.0-194; BIP-110 1 × c2pool; BCH 3 × 77.0.0-12, 2 × v18.0.0-41; DGB 2 × 77.0.0-12 | `/peer_versions` of each node |

## Corrections after the fact check of 2026-11-27
| Block | Source |
|---|---|
| mk-u38 thresholds count shares; work weighting only in the tail guard | `src/impl/ltc/auto_ratchet.hpp` (vote_pct, tail-work condition); p2pool-merged-v36 |
| mk-u44 each share is verified by its own version (v36_active = VERSION ≥ 36) | `src/impl/ltc/share_check.hpp:2069-2074`; p2pool `data.py:1519` |
| mk-u45 CONFIRMED ~100 shares early, 24,000+ GENTX failures overnight | c2pool commit `a5f17c4e58` (31 March 2026) |
| mk-u57 a found LTC block is sent full (HogEx, no room in compact block v2) | c2pool #2144 and the LTC block relay code |
| mk-u102 `--ltc-mweb-ext litecoind`; default none | `src/c2pool/main_ltc.cpp:680, 1028, 1406` |
| mk-u39 July 2026 false-activation modes guarded; class not claimed closed | README.md:299-308 |
| mk-98 whale departure: below 50% of the 30-minute average, easiest target the clamp allows, non-consensus | `src/impl/ltc/whale_departure.hpp:4-18` |
| mk-08 "the script types" (no interpreter in src/btclibs as of 2026-11-27) | `src/btclibs/` |
| da-23 example runs (getblockheader nTime; tip height ≥ 10) | run locally against a stub RPC |
| da-42 the emergency rule comes from p2pool V36 | `src/impl/ltc/share_tracker.hpp:2013-2014` |
| da-25 a window retarget depends on the timestamps at its two ends | Bitcoin Core `src/pow.cpp:39-43` |
| wm-19 small donation output to a fixed script beside the miners' outputs | README.md:308-320 (donation script) |
| tr-c3 redistribution target depends on the `--redistribute` mode | README.md:939-946; `src/core/stratum_server.cpp:1372-1384`; `src/core/web_server.cpp:503-548` |
| ld-12 v28.1 refuses a chainstate in the old 'c' format (`-reindex-chainstate`) | Bitcoin Core `src/node/chainstate.cpp:119-124`, `src/txdb.cpp:28-35` |
| ld-24 the block index record holds header, positions and status | Bitcoin Core `src/chain.h:377-388` |
| lk-dash-01 since v0.2.12.9 | README.md:28 |
| lk-30 block 1,430, R = 6,989 over the first 4,032 hashes | recomputed from block hashes |

## Open items
1. Hand-check in a browser: Medium links, the lists.linuxfoundation.org archive links, diyhpl.us transcripts (all refuse automated clients).
2. Find the current home of the gnusha.org #bitcoin-wizards logs; re-check popeller.io after its maintenance.
3. The `gh-pages` copy of the LevelDB article still carries the Stack Exchange text under "© technocore.one, all rights reserved".
