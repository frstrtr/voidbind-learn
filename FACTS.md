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
| 1.8: Section 1.8 is read at c2pool `master` `17c3bc83bba6a6bf88469814daad43aac97f67d7` (#2788, merged 2026-12-17), which has #2787 (`76cee23af`); both came after v0.2.12.20 | `git log --oneline v0.2.12.20..17c3bc83b` lists both |
| 1.8: `last_block`, `last_block_ts`: height and time of the highest row of the node's own chain that `/recent_blocks` lists with `main_chain: true`, at or below the parent-chain template height when known; `0` and `null` with none | at 17c3bc83b: src/core/web_server.cpp:4800-4822, 5919-5939 (rule), 3945-3948 (own chain), 5887-5895 (main chain), 4228 (`/recent_blocks` `main_chain`); src/core/web_server.hpp:2268-2271 (0 / null) |
| 1.8: `last_block_found`: time of the same row; `null` with none | at 17c3bc83b: src/core/web_server.cpp:8564-8567, 8583-8587 |
| 1.8: `fee`, `fee_percent`: the node-owner fee in percent; on Litecoin the `--fee` value once there is an address to pay it to (owner address, else the payout address), otherwise 0 | at 17c3bc83b: src/core/web_server.cpp:8390-8391; src/core/web_server.hpp:1159-1163, 2936; src/c2pool/main_ltc.cpp:2746-2748, 6432-6434 |
| 1.8: `donation_percent`, `donation_proportion`: the author fee, the donation field of this node's shares (`donation_u16 / 65535`), in percent and as a proportion, as p2pool | at 17c3bc83b: src/core/web_server.cpp:8376-8393; src/c2pool/main_ltc.cpp:6427; p2pool/p2pool `p2pool/web.py:180` at 53c438bb (`donation_proportion=wb.donation_percentage/100`) |
| 1.8: `author_fee_percent` = `donation_u16 × 100 / 65535`; `--give-author` 0.1% by default → 66 → 0.1007095… | at 17c3bc83b: src/core/web_server.cpp:8388-8389, 8394; src/core/author_fee.hpp:19-30; src/core/test/web_server_dashboard_data_test.cpp:746-762 |
| 1.8: `pool_author_fee_percent`: the donation output's share of the `/current_payouts` outputs, in percent; `null` with no outputs or no donation script; only the LTC node sets the web donation script | at 17c3bc83b: src/core/web_server.cpp:4774-4777, 8774-8806; src/core/web_server.hpp:1200-1202; src/c2pool/main_ltc.cpp:6458 (the only non-test caller of `MiningInterface::set_donation_script`); src/core/test/web_server_dashboard_data_test.cpp:778-796 |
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
| 5.1: Tag `v0.2.12.20` is the annotated tag object `54d94aa5342d1de9282b535f901feaa18d0719b5` (tagger frstrtr, message "c2pool v0.2.12.20", tagged 2026-12-17 07:37:57 UTC), signed, pointing to commit `7c45fffa7a1435fc86d35bc4a9840a795792684a`. It replaced the unsigned tag object `e11912361dab09fc89c0ec930f0346674d49da7d` on the same commit | `git ls-remote https://github.com/frstrtr/c2pool refs/tags/v0.2.12.20*`; `gh api repos/frstrtr/c2pool/git/tags/54d94aa5342d1de9282b535f901feaa18d0719b5`; read 2026-12-17 |
| 5.1: The XMR build guide gives `git tag -v` and `git verify-commit`; take the commit id from a place you trust | docs/xmr-lane/BUILD-FROM-SOURCE.md:98-109 (`git tag -v "$C2POOL_REF"` at 107, `git verify-commit HEAD` at 108) |
| 5.1: `git tag -v v0.2.12.20` reports a good signature: `Signature made Thu Dec 17 11:37:58 2026 +04` (07:37:58 UTC; gpg prints it in the local time zone, the page shows UTC), `using EDDSA key 99556F8DE6AD66057A1A10EC50AB1379285EFE76`, `Good signature from "frstrtr <…>" [unknown] (the page shortens the key's user ID)`, the warning that the key is not certified with a trusted signature, and `Primary key fingerprint: 9955 6F8D E6AD 6605 7A1A  10EC 50AB 1379 285E FE76`; status lines `GOODSIG 50AB1379285EFE76` and `VALIDSIG 99556F8DE6AD66057A1A10EC50AB1379285EFE76`. The page shortens the user ID address | `git tag -v v0.2.12.20` in a clean keyring holding the 11 keys from https://github.com/frstrtr.gpg, 2026-12-17 11:41 +04; and `gpg --verify` of the tag signature and payload served by the GitHub API, same keys, 2026-12-17 (TZ=UTC gives `Thu Dec 17 07:37:58 2026 UTC`) |
| 5.1: GitHub shows tag v0.2.12.20 as "Unverified": the e-mail address in the key's user ID is not the tagger's; gpg's check does not use that address | `gh api repos/frstrtr/c2pool/git/tags/54d94aa5342d1de9282b535f901feaa18d0719b5` → verification.verified false, reason `bad_email` (read 17 Dec 2026) |
| 5.1: The not-certified warning stays until the reader certifies the key | gpg trust model: a valid signature by a key with no trusted certification path is reported with that warning (seen in both checks above) |
| 5.1 (not on the page as a command): give gpg the full fingerprint `99556F8DE6AD66057A1A10EC50AB1379285EFE76` or the key id `50AB1379285EFE76`. `99556F8D` is the start of the fingerprint, not a key id: `gpg --list-keys 99556F8D` finds no key, `gpg --list-keys 50AB1379285EFE76` finds it | same keyring, 2026-12-17 |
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
| Mercatura P2Pool (README title Mercapool), binary `mercatura-p2pool`, for the Mercatura network; derived from C2Pool V36 at `1b70becb08`; AGPL-3.0-or-later, Mercatura Core a separate MIT-licensed application; not a production release, mainnet serving disabled; does not continuously track c2pool or promise wire compatibility; share protocol 1, mandatory PQ share peers, no classical share-network fallback; NOTICE keeps the upstream notices, the original c2pool NOTICE at `docs/history/C2POOL_NOTICE`; last commit `23ef831c` on branch v0.1, 2026-12-13 21:28 -08:00 (2026-12-14 UTC). "MCA" is not defined there as a name or ticker | its README and NOTICE at https://git.mercaturacore.com/Mercatura-Core/Mercatura-P2Pool (branch v0.1), read 2026-12-15; github.com/Mercatura-Core/Mercatura-P2Pool answers 404 on 2026-12-16 |
| `1b70becb08f3f424ab2de3846edff705218626ac` committed in c2pool on 2026-12-07 02:05:24 +04:00, i.e. 2026-12-06 22:05 UTC | `git show -s 1b70becb08f3f424ab2de3846edff705218626ac` in frstrtr/c2pool |
| fk-dates: for a fork, GitHub's last-push date can be earlier than its creation date; a fork carries c2pool's push history, so its last push can be the last push to c2pool before the fork was made | `gh api repos/<owner>/c2pool`, read 2026-12-17: Armor-Network `created_at` 2026-01-30T18:11:09Z, `pushed_at` 2025-07-10T23:12:51Z; tccorp `created_at` 2024-04-23T17:38:45Z, `pushed_at` 2024-04-21T05:47:39Z; BlackPeter13 `created_at` 2025-02-02T16:46:23Z, `pushed_at` 2024-12-14T05:02:24Z (all `fork: true`, parent frstrtr/c2pool). The last c2pool commit before each creation date, in a clone of frstrtr/c2pool with its tags: `git log -1 --until=2026-01-30T18:11:09Z --format='%H %cI' --tags` gives `bbd348f63fc74d6a2db248e9cba992c05e5b53c7` 2025-07-11T03:12:40+04:00 (23:12:40Z, 11 s before Armor-Network's `pushed_at`), the tip of tag `archive/test-LTC-src` and not on master; on `origin/master` the same command gives `7f999eb7b6a7a5e3dbfc2193aa52babc2e13b1c5` 2025-07-11T01:39:27+04:00. `git log -1 --until=2025-02-02T16:46:23Z --format='%H %cI' origin/master` gives `6cfda77eff37f13038293c17bfe68c5c7911c469` 2024-12-14T09:02:24+04:00, and with `--tags` instead of `origin/master` `0d0f40e2bd504663c5f9ca79d419b2cce9946715` (tags `archive/test-LTC`, `archive/test-LTC-src`) at the same time: 05:02:24Z, the same second as BlackPeter13's `pushed_at`. Seven rows of the table show it: Armor-Network, BlackPeter13, hash-proxy, tccorp, uilim-test, RomarioRodriguez, 5133n |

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
| BCH: makes v35 and votes for v36 (the same words as on the connect page): each share carries `desired_version` 36 and is built at the version of the share it builds on, 35 from a cold start and on today's chain; the node never raises that version itself; 4,320 shares, 60 s; flat; cap SPREAD 3; 0.5% finder; rest to donation | impl/bch/config_pool.hpp:66, 82, 89-90; impl/bch/pool_entrypoint.hpp:497-498, 507-508, 557-563, 646, 876-893, 923 (c2pool 76cee23af); impl/bch/share_tracker.hpp:1526-1531; impl/bch/share_check.hpp:985-991, 1018-1020 |
| "Finder and donation output" column, fq-pplns-p: each share's weight is split by its `donation` field (out of 65535): `att × donation` is the donation part, `att × (65535 − donation)` goes to the share's address. Miners and the finder are paid by integer (floor) division; the donation output gets the subsidy (DASH: the miners' part after masternode, platform and superblock payments) minus every miner and finder amount, i.e. the donation part plus the rounding remainder | LTC impl/ltc/share_tracker.hpp:2370-2386, impl/ltc/share_check.hpp:1247-1250, 1277-1309; BTC impl/btc/share_tracker.hpp:2212-2228, 3402-3418, impl/btc/share_check.hpp:1196-1198, 1250, 1257; BIP-110 impl/bip110/pool/share_tracker.hpp:1941-1957, impl/bip110/pool/share_check.hpp:1092-1094, 1146, 1153; BCH impl/bch/share_tracker.hpp:1655-1661, impl/bch/share_check.hpp:983-987, 1018-1029; DGB impl/dgb/share_tracker.hpp:3244-3260, impl/dgb/coin/pplns_payout_split.hpp:17-21, 134, 143; DASH v16 impl/dash/share_check.hpp:960-993, 1005, 1015, 1017-1042 ("leftover (rounding + donation weight)"); DASH v36 impl/dash/pplns_v36.hpp:23-26, 157-177, 242, 246-250, 272, 298-301 (c2pool 76cee23af; the same lines at 32ea6708d, these share_check and pplns files are unchanged) |
| fq-pplns-p: a node sets the `donation` field, normally from `--give-author`, default 0.1% (u16 66) | core/author_fee.hpp:18-30, 46-50; c2pool/main_ltc.cpp:1024; c2pool/main_btc.cpp:313; c2pool/main_bch.cpp:920; c2pool/main_dgb.cpp:332; c2pool/main_dash.cpp:14058, 5193-5199; c2pool/main_bip110.cpp:2953 (c2pool 76cee23af). "Normally": a share of work without a usable address under `--redistribute split` carries 32768 instead, core/author_fee.hpp:32-39 |
| fq-pplns-p: with share version 36 the donation output carries at least 1 satoshi, taken from the largest miner payout when the remainder is 0 | impl/ltc/share_check.hpp:1323-1339; impl/btc/share_check.hpp:1271-1287; impl/bip110/pool/share_check.hpp:1167-1183; impl/dgb/coin/pplns_payout_split.hpp:147-164; impl/dash/pplns_v36.hpp:274-293 (c2pool 76cee23af) |
| fq-pplns-p: with older share versions the window holds at most (Window − 1) shares: max(0, min(height, REAL_CHAIN_LENGTH) − 1) from the grandparent, so 4,319 for the 4,320-share p2pool-dash window | the window-start row above; impl/dash/share_check.hpp:929-930, 942-944; impl/dash/config_pool.hpp:42-43 (c2pool 76cee23af) |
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
| DASH v36 row: the c2pool share chain (a custom `--network-id`, stratum 7913 on the voidbind nodes) and `--net dash-v36` have the same values in every column: both run ISOLATED_V36_PROFILE (share version 36); window `chain_length()` 4,320 and share period `share_period()` 20 s depend only on testnet; weight half-life `chain_length()/4` = 1,080; no work cap; no finder fee, the same donation rule. The named network differs only in identity, P2P port (8998), seeds and log lines | impl/dash/config_pool.hpp:41-42, 112-120, 228-235, 245-263, 353-354, 384-387; impl/dash/pplns_v36.hpp:96-100, 133, 209-229, 246-250; impl/dash/params.hpp:115-117, 178-194; c2pool/main_dash.cpp:1728-1735, 1770, 1901, 1914 (the only other uses of `is_named_v36_network`) (c2pool 76cee23af; config_pool.hpp, pplns_v36.hpp and params.hpp are unchanged since 32ea6708d) |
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
| BCH: binary `c2pool-bch`; IDENTIFIER b826c0a51ddc2d2b, PREFIX ac9a8fda9a911bce; P2P 9349; makes 35, votes for 36 (`desired_version` 36). The ref hash and the share are built at the version of the share they build on: 35 from a cold start (the CROSSING_FLOOR_VERSION default) and on today's chain. The node never raises that version itself; the 60%-by-work ratchet named in config_pool.hpp:80-82 is not wired to it, "the ratchet-driven upgrade to v36 is a follow-up slice" | c2pool/CMakeLists.txt:309; impl/bch/config_pool.hpp:178, 177, 65, 80-82; impl/bch/pool_entrypoint.hpp:497-498, 507-508, 557-563, 646, 876-893, 923 (c2pool 76cee23af) |
| BCH: test against frstrtr/p2poolBCH @ 6603b79 `p2pool/networks/bitcoincash.py`; same bytes in the p2pool-merged-v36 BCH network | impl/bch/test/g0_canonical_pin_test.cpp:13-16, 26-28, 79-80, 113 |
| DGB: binary `c2pool-dgb`; IDENTIFIER 4b62545b1a631afe, PREFIX 1c0553f23ebfcffe; P2P 5024; makes 35, 36 only with `--v36-ratchet`; refuses below 35 | c2pool/CMakeLists.txt:264; impl/dgb/config_pool.hpp:131, 129, 36; c2pool/main_dgb.cpp:1780-1795, 3527; impl/dgb/share.hpp:293-297 |
| DGB: test `G1OracleByteParity.IsolationPrimitivesPrefixIdentifier` against the python p2pool DGB network values | impl/dgb/test/g1_oracle_byte_parity_test.cpp:57-58, 87-92 |
| Live voidbind P2P ports: LTC 9326, DASH p2pool-dash 8999, BTC 9333, BIP-110 9337, DGB 9435 (`--sharechain-port 9435`), BCH 9349 not reachable from outside | `/node_info` `p2p_port`; TCP connect; node command lines |
| Live stratum: LTC `voidbind.com:9327` (`external_ip` voidbind.com), DASH 7903, BTC 9334, BIP-110 `158.220.92.171:9336` (`external_ip`), BCH 9534, DGB 9434; the 109.123.238.32 Dash node runs the p2pool-dash chain on 8999 / 7903 | `/node_info` `worker_port`, `external_ip`; TCP connect; node command lines |
| cn-t, c2pool Dash share chain: `c2pool-dash` joins it with `--network-id` and `--prefix`; their values are not in the source and are given in the README section "Run your own node (recommended)"; P2P 8996 (`--listen 8996`), peers `dash.voidbind.com:8996` and `109.123.238.32:8996`, stratum 7913 | README.md:54-93 (c2pool 76cee23af); the network-id value occurs nowhere under src/ (`git grep`); the values are deliberately not written on this site |
| cn-t, c2pool Dash share chain: share version 36; a custom `--network-id` runs the v36 profile, a chain no p2pool-dash node can join | impl/dash/config_pool.hpp:245-263, 353-354, 384-387; impl/dash/pplns_v36.hpp:5-6; c2pool/main_dash.cpp:902-910 (c2pool 76cee23af) |
| cn-t, c2pool Dash share chain: live values on 17 December 2026 | dash.voidbind.com `/node_info`: `p2p_port` 8996, `worker_port` 7913; TCP connect from outside to dash.voidbind.com:8996, :7913 and 109.123.238.32:8996, :7913 succeeded; 109.123.238.32 is the address of sg.dash.voidbind.com (DNS, 2026-12-17), which README.md:29-34 names as a second server of the same pool |
| cn-what: the c2pool Dash share chain is the exception to compiled values | the two rows above |
| Peers on 14 Dec 2026 ~15:25 +04: LTC 3 × c2pool; DASH p2pool-dash 3 × c2pool, 1 × dash-v1.0.6-2, 1 unknown; BTC 7 × 16.0-194; BIP-110 1 × c2pool; BCH 3 × 77.0.0-12, 2 × v18.0.0-41; DGB 2 × 77.0.0-12 | `/peer_versions` of each node |

## run-a-node (N)
c2pool source: `frstrtr/c2pool` master @ `1f9e0fcecd3c68181a53eba8f2b3d82253c7f718` (2026-12-16 09:54 +04). Paths are relative to the c2pool repository root. The number before each claim is the section of the page. The fr, ru, de and zh pages make the same claims with the same sources.
Rows marked "(c2pool 76cee23af)" cite master at commit `76cee23af8d310241229f16bfcb85f914bee1365` (2026-12-17).

| Claim | Source |
|---|---|
| 1: c2pool is a C++ reimplementation of p2pool. It targets the V36 share format and ships one binary per parent chain, `c2pool-<coin>` | README.md:130, README.md:145 |
| 1: Several parents also merge-mine AuxPoW child chains in the same coinbase | README.md:145 |
| 1: Each node keeps a copy of a shared share chain and pays miners from it. In the default integrated mode, payouts are PPLNS computed from the share chain | README.md:691-693 |
| 1: Block rewards go straight into the block's coinbase, to addresses the miners control. c2pool holds no wallet and never takes custody of coins | docs/FAQ.md:86-90 |
| 1: No coin daemon on most chains. The LTC binary runs embedded LTC and DOGE template nodes, with no litecoind, dogecoind or config file | README.md:293-296 |
| 1: BTC, DGB, BCH, DASH and BIP-110 nodes can run with no coin daemon on the serve path | README.md:149-154, README.md:157-158 |
| 1: What is production and what is not, per the repo: only the LTC (+DOGE) and Dash lines are in production use. BTC, DGB and BCH are "live" on public voidbind nodes, which is not a production-maturity claim. BIP-110 and XMR are experimental | README.md:149-161 |
| 2.1: Packages are built per parent chain and named `c2pool-<coin>-<version>-<platform>`, for `ltc`, `btc`, `dgb`, `dash`, `bch` and `bip110` | README.md:181; .github/workflows/release.yml:87 |
| 2.1: The release workflow produces, for each coin | .github/workflows/release.yml:309, 810, 828, 1088, 1138 |
| 2.1: plus one `SHA256SUMS` over every package | .github/workflows/release.yml:1145, 1165-1170 |
| 2.1: and, from v0.2.7 on, `SHA256SUMS.asc` | README.md:197-198 |
| 2.1: Linux: glibc 2.38 and libstdc++ from GCC 13 or later (Ubuntu 24.04+, Debian 13+). The packages do not start on Ubuntu 22.04 or Debian 11/12, so build from source there | README.md:185 |
| 2.1: macOS: one universal binary for Apple Silicon and Intel; macOS 26.0 or later; no Homebrew needed | README.md:186 |
| 2.1: Windows: the installer bundles the VC++ Runtime and firewall rules | README.md:187 |
| 2.1: Linux install from a release tarball (the commands shown) | doc/build-unix.md:9-16 |
| 2.1: `start.sh` finds the `c2pool-<coin>` binary next to it and starts it with that coin's command line. Extra arguments are appended to the node command line | start.sh:5-16, start.sh:41-52, start.sh:274 |
| 2.1: Since v0.2.12.7 the Linux packages also run without `start.sh` | CHANGELOG.md:21 |
| 2.2: Each release includes `SHA256SUMS`. Releases from v0.2.7 on also include a detached signature, `SHA256SUMS.asc` | README.md:197-198 |
| 2.2: The maintainer key is published at `https://github.com/frstrtr.gpg`, fingerprint `99556F8DE6AD66057A1A10EC50AB1379285EFE76` | README.md:199-200 |
| 2.2: On Windows (PowerShell), run `Get-FileHash c2pool-*-setup.exe -Algorithm SHA256` and compare the result with the hash in `SHA256SUMS` | README.md:202-216 |
| 2.2: `SHA256SUMS` is one file covering every package produced | .github/workflows/release.yml:1145, .github/workflows/release.yml:1165-1170 |
| 2.2: Release binaries are built from the tagged commit. To check one yourself, build that tag and compare its SHA256 with `SHA256SUMS`. Exact reproducibility depends on compiler version and build environment | README.md:218-227 |
| 2.3: Tested platforms: Ubuntu 24.04.4 with GCC 13.3, macOS 26.6 with Apple Clang 21.0, and Windows 11 with MSVC 2022, all with Boost 1.90 from Conan | README.md:171-175 |
| 2.3: Linux (Ubuntu 24.04) build commands, checkout of a release tag | README.md:233-248 |
| 2.3: The binary lands at `build/src/c2pool/c2pool-<coin>` | doc/build-unix.md:234-238 |
| 2.3: Build Release. A Debug build is several times larger and slower and is meant for development only | README.md:258-260 |
| 2.3: If compilation is killed mid-way for lack of RAM, lower parallelism, e.g. `-j1` | doc/build-unix.md:51-52, doc/build-unix.md:382-385 |
| 2.3: Ubuntu 22.04: its `libsecp256k1-dev` (0.1) is too old. Build libsecp256k1 v0.8.0 from source with the recovery module on first | README.md:262-266; doc/build-unix.md:102-108 |
| 2.3: Ubuntu 26.04 is documented as theoretical, not exercised in CI | README.md:268 |
| 2.3: macOS build commands | README.md:277-287 |
| 2.3: Windows: Visual Studio 2022, CMake, Conan 2 and a libsecp256k1 built from source; see the full guide | doc/build-windows.md:42-110 |
| 2.3: The guide builds `--target c2pool`, which is the LTC dev alias | doc/build-windows.md:105; README.md:2144 |
| 2.3: Choosing coin targets. One CMake target per coin | README.md:2140-2149; src/c2pool/CMakeLists.txt:181, 209, 264, 309, 367, 437 |
| 2.3: `c2pool-dgb`, Notes: the target compiles the embedded DOGE aux arm (`AUX_DOGE`) itself | src/c2pool/CMakeLists.txt:266-279 |
| 2.3: Dash needs BLS. `c2pool-dash` verifies quorum commitments, ChainLocks, InstantSend locks and governance votes with dashbls, which is built once with `scripts/build_dashbls.sh` | README.md:303-307 |
| 2.3: Dash BLS build commands, run from inside `build/` | README.md:309-316 |
| 2.3: A `bls=stub` build refuses to start in the daemonless posture (exit 2). Without dashbls, the `c2pool-dash` target fails to build; every other binary builds as usual | README.md:320-332 |
| 2.3: The packaged `c2pool-dash` is built with BLS | doc/build-unix.md:21-22 |
| 2.3: Optional: TLS stratum. The `--stratum-tls` listener needs a build with OpenSSL (CMake `C2POOL_STRATUM_TLS`). It is off by default on macOS and Windows for now; `--version` says `tls=on` or `tls=off` | README.md:1333-1336; CMakeLists.txt:156 |
| 3: General conventions for the per-coin binaries | README.md:1551-1560 |
| 3: `--data-dir PATH` roots all per-instance state (default `~/.c2pool`) on ltc, dash, btc, dgb and bch. Give each instance its own data dir when you run two on one host | README.md:999-1005, README.md:1371 |
| 3: `c2pool-bip110` takes no `--data-dir` | README.md:1429-1432 |
| 3: Default ports by binary | README.md:1564-1575 |
| 3: with the stratum port that `start.sh` binds | start.sh:59-98 |
| 3: `c2pool-ltc`, Coin P2P: embedded LTC + DOGE (LTC 9333, DOGE 22556) | doc/build-unix.md:352-353 |
| 3.1: Binary: `c2pool-ltc` | README.md:149 |
| 3.1: Coin daemon: none. Embedded LTC and DOGE template nodes are on by default | README.md:293-296, README.md:988-989 |
| 3.1: An external litecoind is optional: `--no-embedded-ltc --coind-address 127.0.0.1 --coind-rpc-port 9332 --rpcuser … --rpcpassword …` | README.md:845-848 |
| 3.1: Minimal command line: no flags at all. Running it with no arguments equals `--integrated --embedded-ltc --embedded-doge --wait-for-peers` plus the compiled header checkpoints | README.md:977-983 |
| 3.1: `start.sh` runs `--integrated --net litecoin --dashboard-dir <package>/web-static` when no YAML config is present | start.sh:60-70 |
| 3.1: `./c2pool-ltc` with no flags, and with `--address` and `--fee` (node-owner fee) | README.md:831-836 |
| 3.1: Payout address flags: miners put their own payout address in the stratum username, so no `--address` is needed | README.md:298-299, README.md:921-924 |
| 3.1: `--address`: operator payout address, used as the fee destination and fallback | README.md:1473, README.md:923-924 |
| 3.1: `--node-owner-address`: node-owner payout address | README.md:1476 |
| 3.1: `-f` / `--fee`: node-owner fee percent, default 0 | README.md:1475, README.md:995 |
| 3.1: `--node-owner-merged-address`: the owner's DOGE address | README.md:1480 |
| 3.1: `--give-author`: author donation percent, default 0.1 | README.md:1474 |
| 3.1: `--redistribute`: where shares from an empty or invalid login go; default `split` (50% node owner, 50% donation) | README.md:1477 |
| 3.1: Ports: P2P 9326 (`--p2pool-port`), stratum 9327 (`-w`), web 8080 (`--web-port`) | README.md:995-998 |
| 3.1: On `--testnet`: P2P 19326, stratum 19327 | README.md:1007-1011 |
| 3.1: Modes: `--solo` and `--custodial` are disabled since v0.2.11.1. `c2pool-ltc` refuses to start in them, so use the default integrated mode | README.md:698-701 |
| 3.1: More merged chains: PEP, LKY, SHIC and others can be added with `--merged SYMBOL:CHAIN_ID:HOST:PORT:USER:PASS` against an external daemon. They are not production-tested, and BELLS and JKC (segwit) are not supported yet | README.md:132, README.md:1042-1057 |
| 3.1: Settings file: TOML at `<data-dir>/c2pool.toml` or `--settings PATH`. The command line always wins. Money-class keys need a `[gate].money_ack_hash` from `--ack-money-settings` | README.md:1358-1381 |
| 3.1: Commented examples are in `config/examples/` | README.md:1362-1364 |
| 3.1: The YAML `--config` file is deprecated | README.md:1434-1442 |
| 3.2: Binary: `c2pool-btc` | README.md:151 |
| 3.2: Coin daemon: optional. A coin source is mandatory: `--coin-p2p-discover` (daemonless discovery that streams headers with no bitcoind) or `--bitcoind HOST:PORT` (a bitcoind P2P endpoint). Without either, the binary prints usage and exits 1 | README.md:1733-1736, README.md:1755-1756 |
| 3.2: `--coin-rpc HOST:PORT` with `--coin-rpc-auth PATH` adds a `submitblock` backup; omit both to run daemonless | README.md:1765-1766 |
| 3.2: Minimal command line (what `start.sh` runs) | start.sh:78-83 |
| 3.2: The documented public-pool form adds `--data-dir`, `--fee 0.1 --node-owner-address <your-BTC-address> --give-author 0` | README.md:1738-1742 |
| 3.2: Payout address flags: `--node-owner-address ADDR` (P2PKH/P2SH/P2WPKH; an undecodable address disables the fee), `-f` / `--fee PCT` (needs `--node-owner-address`), `--give-author PCT` (default 0.1) | README.md:1768-1770 |
| 3.2: Ports: share chain 9333 (`--sharechain-port`), stratum and dashboard off until bound, coin P2P 8333 | README.md:1567, README.md:1759-1762 |
| 3.2: Merged: Namecoin embedded merged mining is in development | README.md:151 |
| 3.3: Binary: `c2pool-bch` | README.md:153 |
| 3.3: Coin daemon: none required. `--pool` is the pool run-loop. It refuses to start without `--peer` or `--coin-p2p-discover`; `--peer` with port 0 turns on the seed-discovery ladder | README.md:1819, README.md:1833, README.md:1837, README.md:1844 |
| 3.3: `--rpc-conf PATH` points at a BCHN `bitcoin.conf` for an external-RPC fallback | README.md:1843 |
| 3.3: Minimal command line (what `start.sh` runs) | start.sh:89-93 |
| 3.3: Payout address flags: `--node-owner-address ADDR`, `-f` / `--fee PCT` (needs `--node-owner-address`), `--give-author PCT` (default 0.1) | README.md:1847-1849 |
| 3.3: Ports: share chain 9349 (fixed), stratum and dashboard off until bound, coin P2P 8333 | README.md:1569 |
| 3.4: Binary: `c2pool-dgb`. DigiByte runs as its own Scrypt parent chain, not as an AuxPoW child of Litecoin | README.md:152, README.md:163 |
| 3.4: Mainnet only: there is no `--testnet` flag | README.md:1776-1778 |
| 3.4: Coin daemon: none required. `--run` stands up the node; without it the binary runs a self-test and exits. `--coin-p2p-discover` is daemonless discovery; `--coin-daemon HOST:PORT` targets a `digibyted` P2P port; `--coin-rpc` with `--coin-rpc-auth` adds a `submitblock` arm | README.md:1793, README.md:1799-1802 |
| 3.4: Minimal command line (what `start.sh` runs) | start.sh:84-88 |
| 3.4: Payout address flags: operator payout goes through `-f` / `--fee` or `--redistribute`, with `--node-owner-address` as the destination | README.md:1778-1780, README.md:1806-1809 |
| 3.4: `--redistribute` defaults to `pplns`; `split` is not available on DGB yet | README.md:1806 |
| 3.4: Ports: share chain 5024 (`--sharechain-port`), stratum and dashboard off until bound, coin P2P 12024 | README.md:1568 |
| 3.4: Merged: DOGE as an embedded aux chain via `--merged` (DOGE chain_id 98, P2P 22556) | README.md:1810 |
| 3.5: Binary: `c2pool-dash` | README.md:150 |
| 3.5: Coin daemon: none. A bare `--run` with no `--coin-rpc` is daemonless: every embedded serving lever defaults on | README.md:365-369, README.md:1596-1600 |
| 3.5: With `--coin-rpc H:P` (and `--coin-rpc-auth`, default `~/.dashcore/dash.conf`), dashd is kept as a reward-safe fallback | README.md:1591-1593, README.md:1622-1623 |
| 3.5: A node that runs with `--coin-rpc` must be on v0.2.12.18 or later before Dash Core v24 activates | README.md:358-360 |
| 3.5: Trust anchor: a daemonless node trusts the masternode set pinned in the release at the anchor height. The repo explains what is and isn't verified, and how to check it against your own dashd | README.md:705-827 |
| 3.5: Starting it: `start.sh` runs `./c2pool-dash --run --stratum 7903 --dashboard-dir <package>/web-static`, where `<package>` is the unpacked package directory | start.sh:54, start.sh:72-77 |
| 3.5: Dash has no built-in share-chain seed list, so on a fresh data directory that command dials no share-chain peer, and the node mints a chain of its own (section 4.3) | src/c2pool/main_dash.cpp:1809-1810; src/impl/dash/mint_runloop.hpp:1809-1816; README.md:73-74 |
| 3.5: Add `--addnode`, as the c2pool README section Run your own node does | README.md:45-115 |
| 3.5: For the p2pool-dash compatible share chain, the one behind stratum port 7903 on the public voidbind nodes | README.md:82-84 |
| 3.5: For the c2pool Dash share chain (stratum port 7913 on the public voidbind nodes), take the command from that README section; it also sets the chain's own `--network-id`, `--prefix` and `--listen` | README.md:57-77 |
| 3.5: The documented public-pool form adds `--data-dir`, `--coin-p2p-discover --coin-p2p-peers 8`, `--listen 0.0.0.0:8999 --addnode <sharechain-peer>:8999`, `--web-host`, `--web-port`, `--dashboard-dir` and `--node-owner-address <your-DASH-address>` | README.md:1582-1589 |
| 3.5: Payout address flags: `--node-owner-address ADDR`, `-f` / `--fee PCT` (default 0), `--give-author PCT` (default 0.1), `--redistribute` (default `split`) | README.md:1719-1722 |
| 3.5: Ports: share chain 8999 (`--listen`; testnet 18999), stratum off until `--stratum`, dashboard 8080 (`--web-port`, 0 disables), coin P2P 9999 | README.md:1570, README.md:1633, README.md:1703-1704 |
| 3.5: The DASH v36 network (`--net dash-v36`) uses P2P port 8998 | README.md:377-381, README.md:1636 |
| 3.6: Binary: `c2pool-bip110`. Experimental | README.md:154 |
| 3.6: Coin daemon: none. `--run` starts the embedded daemonless fork follower plus stratum. If neither `--coin-p2p-discover` nor `--peer` is given, discovery is switched on automatically | README.md:1873 |
| 3.6: Without `--run` a self-test runs and exits | README.md:1873 |
| 3.6: Dashboard files: the binary takes no `--data-dir`, `--settings` or `--dashboard-dir`. It serves `web-static` relative to the working directory, so start it from a directory that holds a `web-static` copy | README.md:1855-1859 |
| 3.6: Minimal command line (what `start.sh` runs) | start.sh:94-99 |
| 3.6: The documented public-pool form adds `--coin-p2p-discover --coin-externalip <your-public-ip> --fork-checkpoint`, `--stratum 9336 --serve-mempool-txs`, `--give-author 0.1 --fee 0 --node-owner-address <your-BTC-address>` and `--bip110-sharechain --explorer` | README.md:1861-1868 |
| 3.6: Payout address flags: `--node-owner-address ADDR` (alias `--donation`; also the subsidy fallback when a miner's username has no resolvable address), `-f` / `--fee PCT` (default 0), `--give-author PCT` (default 0.1) | README.md:1885-1887 |
| 3.6: Ports: stratum 9336 (on by default; `--no-stratum` disables), share chain 9337 only with `--bip110-sharechain`, dashboard off until `--http`, coin P2P 8333 | README.md:1571, README.md:1880-1882 |
| 3.6: Note: the block reward is effectively zero in fiat today; the repo calls it a decentralized-pool proof, not a revenue venue | README.md:480-485, README.md:492 |
| 3.7: Binary: `c2pool-v37-xmr`. Experimental, and not built by the release workflow | README.md:155 |
| 3.7: Getting it: a package `c2pool-xmr-<version>-linux-x86_64.tar.gz` with a `.sha256` file is produced by `scripts/xmr-node/build-release.sh` | docs/xmr-lane/RUN-A-NODE.md:48-53 |
| 3.7: but no release tag for the XMR node exists yet | docs/xmr-lane/RUN-A-NODE.md:119-121, docs/xmr-lane/RUN-A-NODE.md:592 |
| 3.7: From source: `cmake … -DXMR_BUILD_RANDOMX=ON` and `--target c2pool-v37-xmr`; RandomX is required | docs/xmr-lane/RUN-A-NODE.md:147-157 |
| 3.7: Coin daemon: none. The node talks to the Monero network over levin and makes no monerod RPC call. It starts from a pinned snapshot, whose output-set file you obtain separately | docs/xmr-lane/RUN-A-NODE.md:13-17, docs/xmr-lane/RUN-A-NODE.md:169-213 |
| 3.7: Networks: regtest, stagenet and testnet run a pool. Mainnet runs only `--follow-only` and needs `--i-understand-mainnet` | README.md:155; docs/xmr-lane/RUN-A-NODE.md:537-559 |
| 3.7: Payout addresses: each miner logs in with its own MAIN address (`4…` mainnet, `5…` stagenet). Subaddresses and integrated addresses are refused | docs/xmr-lane/RUN-A-NODE.md:40-44, docs/xmr-lane/RUN-A-NODE.md:428-432 |
| 3.7: Node flags: `--payout-address` (in-process miner), `--node-owner-fee-pct` with `--node-owner-address`, `--give-author-pct` (default 0.1) | docs/xmr-lane/RUN-A-NODE.md:399-402, docs/xmr-lane/RUN-A-NODE.md:419-424 |
| 3.7: Ports: stratum default `127.0.0.1:3333` (`--stratum-bind-host`, `--stratum-port`); dashboard off unless `--web-port` is set; relay port is your choice (`--relay-listen`); the node opens no levin listen port | docs/xmr-lane/RUN-A-NODE.md:300-309, docs/xmr-lane/RUN-A-NODE.md:396, docs/xmr-lane/RUN-A-NODE.md:400, docs/xmr-lane/RUN-A-NODE.md:404 |
| 4.1: IDENTIFIER is the consensus secret. It is hashed into every share's verification hash (`ref_hash`), so a node without the right ID cannot produce valid shares for that chain | src/impl/ltc/config_pool.hpp:169-170; README.md:2134-2135 |
| 4.1: PREFIX is the message-framing prefix on the P2P wire | src/impl/ltc/config_pool.hpp:156-159; src/impl/btc/config_pool.hpp:115-117 |
| 4.1: They are two independent constants. PREFIX is never derived from IDENTIFIER | src/impl/btc/config_pool.hpp:130-136; src/impl/dash/config_pool.hpp:196-199 |
| 4.1: All peers on a chain must agree on PREFIX | src/impl/ltc/config_pool.hpp:184-186 |
| 4.1: The repo also computes a chain fingerprint, `SHA256d(PREFIX \|\| IDENTIFIER)[0:8]` | src/impl/ltc/config_pool.hpp:208 |
| 4.1: `--network-id HEX` overrides IDENTIFIER (padded to 8 bytes) | src/impl/ltc/config_pool.hpp:172-181; src/c2pool/main_ltc.cpp:1865 |
| 4.1: `--prefix HEX` overrides PREFIX. Without it the compiled prefix is kept | src/impl/ltc/config_pool.hpp:184-193; src/c2pool/main_ltc.cpp:1871; src/impl/btc/config_pool.hpp:150-157 |
| 4.1: On `c2pool-dash`, `--prefix` requires `--network-id` | README.md:1637 |
| 4.1: On `c2pool-btc`, `--network-id` alone also stops the public seed list from being dialed | README.md:1760 |
| 4.1: On `c2pool-dash`, a custom id never dials public seeds and keeps its state in its own data-dir subdirectory | README.md:1637 |
| 4.1: LTC note: from 2026-11-13 00:00:00 UTC every LTC share is a share-version-3601 share. Nodes older than v0.2.12.1, and Python p2pool, are no longer on the LTC share chain | CHANGELOG.md:27, README.md:1182-1200 |
| 4.2: `c2pool-ltc`, Behaviour: Highest-priority seed. Falls back to learned peers and built-in bootstrap hosts (V36 nodes only, including `ltc.voidbind.com`) | README.md:1017-1024, README.md:1481 |
| 4.2: `c2pool-btc`, Behaviour: When given, the public seed list is not dialed and the saved address book is reset | README.md:1757-1758 |
| 4.2: `c2pool-dgb`, Behaviour: Pins peers and suppresses the default bootstrap list | README.md:1798 |
| 4.2: `c2pool-bch`, Behaviour: Pins share-chain peers | README.md:1846 |
| 4.2: `c2pool-dash`, Behaviour: `--addnode H:P` (persistent), `--connect H:P` (connect-only) | README.md:1634-1635 |
| 4.2: `c2pool-bip110`, Behaviour: `--bip110-sharechain` arms the share chain on 9337; its first outbound is irreversible. `--sharechain-addnode` overrides the default beacons | README.md:1882-1883 |
| 4.2: `c2pool-v37-xmr`, Behaviour: Pool identity and relay peers come from the pool's operator | docs/xmr-lane/RUN-A-NODE.md:294-300, docs/xmr-lane/RUN-A-NODE.md:393-397 |
| 4.2: DASH v36 network: `--net dash-v36` joins a separate share chain with its own identity and port 8998. It has no public seed nodes yet, so start it with `--addnode` to a known v36 peer | README.md:377-390 |
| 4.3: LTC. By default the node waits until peers deliver shares before opening stratum (`--wait-for-peers`). `--genesis` starts a new chain at once. `--startup-mode auto` waits 60 s, then starts a new chain | README.md:1026-1033 |
| 4.3: These startup switches exist only in `c2pool-ltc`; no other `main_<coin>.cpp` parses them | src/c2pool/main_ltc.cpp:1181, 1876-1881 |
| 4.3: The other binaries. None of them exits for lack of a share-chain peer. They dial once at start, then every 30 s | src/impl/btc/node.cpp:2215-2219, src/impl/bch/node.cpp:1863, src/impl/dgb/node.cpp:1934-1939, src/impl/dash/node.cpp:1339-1344, src/impl/bip110/pool/node.cpp:2161-2167 |
| 4.3: A failed peer is retried after a back-off that starts at 30 s and doubles, up to 120 s for bootstrap and operator-named peers and 1800 s for others | src/pool/peer_link_rule.hpp:135-137 |
| 4.3: `c2pool-btc`, Peers dialed by default: Compiled seed list on 9333; 4 outbound | src/impl/btc/config_pool.hpp:212-221, src/c2pool/main_btc.cpp:1927-1939 |
| 4.3: `c2pool-btc`, Stratum work with no share-chain peer: Served once the embedded header chain gives a template; no share-chain gate | src/c2pool/main_btc.cpp:3031-3040 |
| 4.3: `c2pool-btc`, Own share chain started?: Yes | src/impl/btc/node.cpp:1467-1469, 1482 |
| 4.3: `c2pool-bch`, Peers dialed by default: Compiled seed list on 9349; 8 outbound | src/impl/bch/config_pool.hpp:252-260, src/impl/bch/node.hpp:1295-1297 |
| 4.3: `c2pool-bch`, Stratum work with no share-chain peer: Held only until the coin headers catch up | src/impl/bch/stratum/work_source.cpp:221-229 |
| 4.3: `c2pool-bch`, Own share chain started?: Yes | src/impl/bch/node.cpp:1245-1277 |
| 4.3: `c2pool-dgb`, Peers dialed by default: Compiled seed list on 5024; 4 outbound | src/impl/dgb/config_pool.hpp:151-153, src/c2pool/main_dgb.cpp:1014 |
| 4.3: `c2pool-dgb`, Stratum work with no share-chain peer: Held on mainnet: miners are refused while the node has no share-chain peer | src/impl/dgb/stratum_work_gate.hpp:67-72, src/c2pool/main_dgb.cpp:2341 |
| 4.3: `c2pool-dgb`, Own share chain started?: No, on mainnet | src/c2pool/main_dgb.cpp:2341 |
| 4.3: `c2pool-dash`, Peers dialed by default: None: no compiled seeds, only `--addnode` / `--connect` and peers saved in `addrs.json` | src/c2pool/main_dash.cpp:1772-1774, 1809-1810 |
| 4.3: `c2pool-dash`, Stratum work with no share-chain peer: Served once the embedded coin state can build a template; no share-chain gate | src/c2pool/main_dash.cpp:5768-5772 |
| 4.3: `c2pool-dash`, Own share chain started?: Yes | src/impl/dash/mint_runloop.hpp:1809-1816 |
| 4.3: `c2pool-bip110`, Peers dialed by default: No share chain unless `--bip110-sharechain`; with it, `bip110.voidbind.com:9337`, 4 outbound | src/c2pool/main_bip110.cpp:790-791, 652-654; src/impl/bip110/pool/config_pool.hpp:141-143 |
| 4.3: `c2pool-bip110`, Stratum work with no share-chain peer: Held only while the header chain syncs | src/impl/bip110/stratum/work_source.cpp:112-119 |
| 4.3: `c2pool-bip110`, Own share chain started?: Yes, with `--bip110-sharechain` | src/impl/bip110/pool/node.cpp:1343-1359 |
| 4.3: `c2pool-btc` and `c2pool-bch`: alone with an empty share chain, the node mints a genesis share and logs `[best_share] using RAW head (genesis, no peers)`. Once a peer connects, it logs `[best_share] waiting for verified chain` until a verified head exists | src/impl/btc/node.cpp:1458-1464, 1482; src/impl/bch/node.cpp:1251-1258 |
| 4.3: `c2pool-bch` logs `[BCH-STRATUM] header IBD (height X of Y) -- jobs held until the headers catch up` while its headers sync | src/impl/bch/stratum/work_source.cpp:228-229 |
| 4.3: On `c2pool-btc`, while outbound peers are short, public Bitcoin coin-network seeds (port 8333) are added to the share-chain address book; `--sharechain-addnode` or `--network-id` turns this off | src/c2pool/main_btc.cpp:1954-1960 |
| 4.3: `c2pool-dgb`: on mainnet the work gate holds jobs for `p2pool is not connected to any peers`, `lost contact with digibyted` or `p2pool is downloading shares`, checked in that order | src/impl/dgb/stratum_work_gate.hpp:50, 67-72 |
| 4.3: While held, `mining.authorize` is refused with that reason, open sessions close after 15 s, and the log reads `[DGB-STRATUM] work held, miners refused: <reason>` | src/impl/dgb/stratum/work_source.cpp:901-905, 526; src/impl/dgb/stratum_work_gate.hpp:52, 159 |
| 4.3: The peer requirement is off only on testnet and regtest | src/c2pool/main_dgb.cpp:2341 |
| 4.3: `c2pool-dash`: a fresh data directory started without `--addnode` or `--connect` has no share-chain address to dial, and the `--net dash-v36` seed list is empty too | src/c2pool/main_dash.cpp:1809-1810; src/impl/dash/config_pool.hpp:768-771 |
| 4.3: Learned peers are kept in `<data dir>/<net>/addrs.json` | src/core/addr_store.hpp:56, 67 |
| 4.3: With no peer the node mints on its own chain from genesis; once a peer connects it refuses to mint until a verified head exists | src/impl/dash/mint_runloop.hpp:1809-1816; src/impl/dash/share_producer.hpp:565 |
| 4.3: `c2pool-bip110`: without `--bip110-sharechain` the log reads `M3 sharechain DISABLED ... nothing minted, no sharechain node` | src/c2pool/main_bip110.cpp:790-791 |
| 4.3: With it and no peer, the source says an empty best share "triggers genesis share creation with 100% donation payout" | src/impl/bip110/pool/node.cpp:1343-1359 |
| 4.3: Whichever binary, a node that minted a chain of its own while alone does not stay on it once peers deliver a better one: it switches through the normal share-chain election. On each `think()` pass the node scores every verified chain tail, first by its verified length, counted up to `CHAIN_LENGTH` shares; then by a work rate, the verified work of the newest 15/16 of the window divided by the age of the coin blocks that the oldest `CHAIN_LENGTH`/16 shares build on; then by the work of the tail's best head | src/impl/btc/share_tracker.hpp:65-76, 812-873, 1510-1568 |
| 4.3: Within the winning tail the heads are ranked by work, and the node builds new shares only on the winner | src/impl/btc/share_tracker.hpp:1584-1650; src/impl/btc/node.cpp:1401-1422 |
| 4.3: The shares it minted alone are not on the peer chain, so they earn nothing there: payouts are computed from the share chain | README.md:691-693 |
| 4.3: The other binaries score chains the same way | src/impl/ltc/share_tracker.hpp:63; src/impl/bch/share_tracker.hpp:283; src/impl/dgb/share_tracker.hpp:75; src/impl/dash/share_tracker.hpp:66; src/impl/bip110/pool/share_tracker.hpp:68 |
| 5: Stratum URL `stratum+tcp://<your-node-host>:<stratum-port>` | doc/build-unix.md:18-19; deploy/DEPLOY.md:204-206 |
| 5: Use the stratum port from section 3. With a TLS build and `--stratum-tls [HOST:]PORT --stratum-tls-cert FILE --stratum-tls-key FILE`, miners whose firmware speaks it can use `stratum+ssl://` | README.md:1282-1294 |
| 5: Username: the miner's own payout address, p2pool style, optionally with a worker name | docs/FAQ.md:92-97; README.md:921-924 |
| 5: Since v0.2.12.18, stratum logins on all coins parse as in p2pool | CHANGELOG.md:9 |
| 5: `ADDRESS`, Meaning: Pays that address; the DOGE payout goes to the same key | deploy/DEPLOY.md:213 |
| 5: `ADDRESS.worker`, Meaning: Same, with a worker name | deploy/DEPLOY.md:214 |
| 5: `LTC_ADDR,DOGE_ADDR`, Meaning: LTC + explicit DOGE address | README.md:1074-1078 |
| 5: `ADDRESS+N`, Meaning: Fixed difficulty N in internal units: on LTC and DGB the miner is sent 65536 × N (`+1` sends 65536), on BTC and DASH N itself (c2pool-dash rounds N down to a power of two); vardiff off | README.md:938-954 (rounding: README.md:950); deploy/DEPLOY.md:215 |
| 5: Password: anything, or `d=N` to set the start difficulty (vardiff continues from it) | README.md:948 |
| 5: LTC + DOGE: with only an LTC address, the DOGE payout goes to the matching key automatically for P2PKH/P2WPKH addresses. For a P2SH (segwit-wrapped) LTC address, give the DOGE address explicitly | README.md:1065-1073; docs/FAQ.md:99-110 |
| 5: DASH: a login with no usable P2PKH payout address is redistributed per `--redistribute` | README.md:1722 |
| 5: BIP-110: username `<BIP-110-address>.<worker>`, any password, with a BLAKE2b (Sia-algorithm) miner | README.md:492 |
| 5: XMR: `xmrig -o <node-host>:3333 -u <your-XMR-address> -p <worker-name> -a rx/0 -k` | docs/xmr-lane/RUN-A-NODE.md:434-436 |
| 5: BTC, BCH, DGB: all three use the shared p2pool login parser: the text before the first `+` or `/` is the payout address and an optional worker name, separated by `.` or `_` (`_` wins when both appear) | src/core/stratum_server.cpp:1909-1924; src/core/stratum_username.hpp:122-135 |
| 5: Each binary refuses `mining.authorize` for an address that is not its own coin's | src/core/stratum_server.cpp:2052-2108 |
| 5: `c2pool-btc`, Address forms: `1…` (P2PKH), `3…` (P2SH), `bc1…` | src/impl/btc/address_encoding.hpp:24-37 |
| 5: `c2pool-bch`, Address forms: `1…` / `3…`, or CashAddr with or without the `bitcoincash:` prefix | src/impl/bch/address_encoding.hpp:21-33; src/impl/bch/coin/cashaddr.hpp:205-229, 368-381 |
| 5: `c2pool-dgb`, Address forms: `D…` (P2PKH), `S…` (P2SH), `dgb1…` | src/impl/dgb/address_encoding.hpp:28-32, 42-55 |
| 5: `c2pool-dgb`, Examples: `D<your-DGB-address>.rig1`, `D<your-DGB-address>,D<your-DOGE-address>.rig1` (DOGE is paid to the second address; the worker name goes after it) | src/core/stratum_username.hpp:19-25, 169-197 |
| 5: On BTC, while the chain mints V35 shares, a `bc1p…` (taproot) login is refused | src/impl/btc/stratum/work_source.cpp:1665-1686 |
| 5: On BCH, the address must then be P2PKH or 20-byte P2SH | src/impl/bch/stratum/work_source.cpp:440-466 |
| 5: On DGB, a bech32 login must be lowercase, and P2WSH and P2TR addresses are refused | src/impl/dgb/stratum/work_source.cpp:916-936 |
| 5: The DGB two-address form names the DOGE payout when DOGE merged mining is configured | src/impl/dgb/stratum/work_source.cpp:913-914 |
| 5: In the two-address form, put the worker name after the second address. With `\|`, `;` or a space between the addresses, a worker name after the first address makes the rest of the login part of the worker name, and the DOGE address is not read | src/core/stratum_username.hpp:19-25; test/test_stratum_username.cpp:404-428 |
| 5: With a comma, `D<your-DGB-address>.rig1,D<your-DOGE-address>` is also read as two addresses | src/core/stratum_username.hpp:169-197; test/test_stratum_username.cpp:477 |
| 5: Limits worth knowing on LTC: `--max-stratum-connections` (default 100) and `--max-stratum-connections-per-ip` (default 0, unlimited). Rigs behind one NAT share an address | README.md:1509-1510 |
| 6: The repository ships no unit file for the six main binaries. The units under `deploy/systemd/` run a miner-presence and notification pipeline that polls a node's `/local_stats`, not the node itself | deploy/systemd/README.md:1-13 |
| 6: Working directory. `start.sh` runs the node from the package directory, and `c2pool-btc`, `-dgb`, `-bch` and `-bip110` serve the dashboard from `web-static` relative to the working directory | start.sh:267-269; src/c2pool/main_btc.cpp:3211; src/c2pool/main_dgb.cpp:2637; src/impl/bch/pool_entrypoint.hpp:1061; src/c2pool/main_bip110.cpp:1909 |
| 6: Libraries. `start.sh` puts the package's `lib/` on `LD_LIBRARY_PATH` | start.sh:270 |
| 6: Stopping. `c2pool-ltc`, `-btc`, `-dgb`, `-dash` and `-bip110` handle SIGTERM, systemd's default stop signal | src/c2pool/main_ltc.cpp:953; src/c2pool/main_btc.cpp:1096; src/c2pool/main_dgb.cpp:471; src/c2pool/main_dash.cpp:1630; src/c2pool/main_bip110.cpp:2882 |
| 6: `c2pool-bch` up to `v0.2.12.20`, the newest release, installs no SIGTERM or SIGINT handler, so a systemd stop ends it at once, without the save of its statistics log that runs after a graceful stop; what it gathered since its last periodic save, every 100 s, is lost | tag `v0.2.12.20` (7c45fffa7a1435fc86d35bc4a9840a795792684a): no `SIGTERM`, `SIGINT` or `signal_set` in src/c2pool/main_bch.cpp or src/impl/bch/pool_entrypoint.hpp, and none in any earlier `v0.2.*` tag; periodic save every 100 s and the save after `ioc.run()` returns: src/impl/bch/pool_entrypoint.hpp:1514-1526, 1571, 1586-1595 at that tag (present since `v0.2.6-alpha`). `git tag --contains a96bdb0191ff372dbe3bf44dfbefe508044e12a6` is empty on 2026-12-17 |
| 6: from the next release, and in a `master` build from commit `a96bdb0191ff372dbe3bf44dfbefe508044e12a6` (#2779) on, `c2pool-bch --pool` stops gracefully on SIGTERM and SIGINT and saves its statistics log; its other modes have no such handler | src/impl/bch/pool_entrypoint.hpp:170-196 (`signal_set` on SIGINT/SIGTERM, stratum stop, `ioc.stop()`), 1591-1605 (save every 100 s), 1662-1676 (save after `ioc.run()`; the log exists only with `--http`, 1022-1035); it is installed in `standup_pool_run`, called only from `run_pool`: src/c2pool/main_bch.cpp:759, 862, 1252-1256; `--ibd` (run_ibd :259), `--with-peer-verify` (run_with_peer_verify :387), `--leg-c-capture` (run_leg_c_capture :527) and `--leg-c-capture-p2p` (run_leg_c_capture_p2p :605) run their own `ctx.run()` loops with no handler; no `signal` in main_bch.cpp (c2pool 76cee23af) |
| 6: State. Without `--data-dir`, state goes to `$HOME/.c2pool` | src/core/filesystem.hpp:33-52 |
| 6: `c2pool-bip110` has no `--data-dir` | README.md:1429-1432 |
| 6: Restarts and memory. The source expects systemd to restart a node whose watchdog fires | src/impl/btc/node.cpp:861-866 |
| 6: and suggests a `MemoryMax=` cap, without a value | src/c2pool/main_btc.cpp:1798-1801 |
| 6: LTC node with both full UTXO sets (`--ltc-utxo-full`): 2.8 GiB resident | README.md:894-896 |
| 6: Ordinary systemd choices, not from the source: `User=c2pool`, `network-online.target`, `Restart=on-failure`, `WantedBy=multi-user.target`, the release package unpacked at `/opt/c2pool-<coin>` (with its `lib/` and `web-static/`) and the data directory `/var/lib/c2pool/<coin>`, which the README examples also use | README.md:1584, README.md:1740 |
| 6: For another coin, replace `btc` in the paths and use its `ExecStart` flags and `MemoryMax` value. The flags are the ones `start.sh` gives each binary, with the dashboard bound to the loopback address (rows below) | start.sh:59-99 |
| 6: `c2pool-ltc`, `ExecStart` flags: `--integrated --net litecoin --dashboard-dir /opt/c2pool-ltc/web-static --data-dir /var/lib/c2pool/ltc --node-owner-address <your-LTC-address>` | src/c2pool/main_ltc.cpp:1402, 1368, 2054, 1337, 1728 |
| 6: `c2pool-btc`, `ExecStart` flags: `--coin-p2p-discover --stratum 9332 --http 127.0.0.1:8080 --data-dir /var/lib/c2pool/btc --node-owner-address <your-BTC-address>` | src/c2pool/main_btc.cpp:390, 443, 457, 367, 526 |
| 6: `c2pool-bch`, `ExecStart` flags: `--pool --coin-p2p-discover --stratum 9348 --http 127.0.0.1:8080 --data-dir /var/lib/c2pool/bch --node-owner-address <your-BCH-address>` | src/c2pool/main_bch.cpp:975, 976, 985, 995, 956, 1099 |
| 6: `c2pool-dgb`, `ExecStart` flags: `--run --coin-p2p-discover --stratum 5025 --http 127.0.0.1:8080 --data-dir /var/lib/c2pool/dgb --node-owner-address <your-DGB-address>` | src/c2pool/main_dgb.cpp:3521, 3578, 3522, 3533, 3504, 3586 |
| 6: `c2pool-dash`, `ExecStart` flags: `--run --addnode dash.voidbind.com:8999 --stratum 7903 --web-host 127.0.0.1 --dashboard-dir /opt/c2pool-dash/web-static --data-dir /var/lib/c2pool/dash --node-owner-address <your-DASH-address>` | src/c2pool/main_dash.cpp:14104, 14123, 14671, 14662, 14094, 14581; `--web-host`: the row "6: dashboard bound to the loopback address" below |
| 6: `c2pool-bip110`, `ExecStart` flags: `--run --http 127.0.0.1:8080 --node-owner-address <your-BTC-address>`, plus `Environment=HOME=/var/lib/c2pool/bip110` | src/c2pool/main_bip110.cpp:2985, 3001, 3070 |
| 6: dashboard bound to the loopback address, as in the "Deploy with an AI agent" prompt (rn-116): `--http 127.0.0.1:8080` on btc, bch, dgb and bip110 (`HOST:PORT` binds one interface), `--web-host 127.0.0.1` on dash | README.md:1709 (`HOST:PORT` binds one interface); README examples with a loopback dashboard: README.md:1876 (dash `--web-host 127.0.0.1`), 2030 (btc `--http 127.0.0.1:8083`), 2074 (dgb), 2114 (bch), 2154 (bip110); flag rows README.md:1994, 2051, 2084, 2130, 2167; parsers src/c2pool/main_btc.cpp:447-452, src/c2pool/main_dgb.cpp:3541-3546, src/c2pool/main_bch.cpp:993-997, src/c2pool/main_bip110.cpp:3011-3012, src/c2pool/main_dash.cpp:14064, 14630-14631 (c2pool 76cee23af; the agent rows below cite the same examples at 1f9e0fce, README.md:1741/1785/1825/1865) |
| 6: `c2pool-ltc` keeps its default: `--http-host` (default 0.0.0.0) binds stratum and the dashboard to the same address, so keep port 8080 closed in the firewall | src/c2pool/main_ltc.cpp:1004, 1395-1397, 2950; src/core/web_server.cpp:16233-16237 (the stratum server takes the web server's bind address); README.md:1444, 1646 (c2pool 76cee23af); same advice as rn-116 step 4-5 |
| 6: Without `--run`, `c2pool-dgb`, `c2pool-bip110` and `c2pool-dash` run a self-test and exit; `c2pool-bch` runs the pool only with `--pool` | start.sh:85, 90, 95; README.md:1608 |
| 6: `c2pool-bip110` ignores unknown flags without an error | README.md:1557-1558 |
| 6: so a typo in `ExecStart` does not stop it; check the startup log. To keep the block explorer that `start.sh` starts for `ltc`, `dash` and `bip110`, use `ExecStart=/opt/c2pool-<coin>/start.sh <extra flags>` instead. It appends your flags to its own and replaces itself with the node (`exec`), so systemd still tracks the node as the main process | start.sh:156-160, 218, 271-274 |
| 6: XMR. The experimental XMR node has its own unit, `scripts/xmr-node/c2pool-xmr.service`, installed (written, not enabled) by `install.sh --user --systemd` or as root. It stops the node with `SIGINT`, restarts on failure and caps memory at 4G | scripts/xmr-node/c2pool-xmr.service:1-32; docs/xmr-lane/RUN-A-NODE.md:62-68 |
| 6: For a user unit that keeps running after logout, an admin runs `loginctl enable-linger <user>` once | docs/xmr-lane/RUN-A-NODE.md:341-348 |
| 7: Version. `c2pool-ltc --version` prints `c2pool-ltc <version> embedded=ltc,doge,nmc` | README.md:1457 |
| 7: `c2pool-dash --version` must end in `bls=dashbls` | README.md:315-322 |
| 7: `--version` also shows `tls=on` or `tls=off` | README.md:1336 |
| 7: Resolved config. `--dump-resolved-config` prints every setting with its source (compiled, file or CLI) and exits without starting the node, on ltc, dash, btc, dgb and bch | README.md:1369 |
| 7: Web dashboard. Open `http://127.0.0.1:8080/` on the node host. It is served from `web-static/` (override with `--dashboard-dir`) | README.md:2023-2027; docs/DASHBOARD_INTEGRATION.md:17-21 |
| 7: Remember that btc, dgb, bch and bip110 serve it only with `--http` | README.md:1554-1556 |
| 7: The dashboard and REST API are not served in LTC `--sharechain` relay-only mode | docs/DASHBOARD_INTEGRATION.md:27-28 |
| 7: REST endpoints to check | README.md:2001-2014; docs/DASHBOARD_INTEGRATION.md:100-109 |
| 7: `/p2p_stats`, What it shows: Per-message P2P counters; `tip_lag_seconds` and `saturation_fraction` are the early-warning signals | docs/DASHBOARD_INTEGRATION.md:111-160 |
| 7: Logs. On the LTC binary the log file is `debug.log` (`--log-file`), with `--log-level` (default `trace`), rotation at 100 MB and a 1000 MB total cap | README.md:1513-1516 |
| 7: It lives in `~/.c2pool/` next to the share-chain LevelDB and the embedded header stores | doc/build-unix.md:358-370 |
| 7: Rotated files go to `<data dir>/logs/` | src/core/log.cpp:161-191 |
| 7: The startup log reports the stratum HTTP and TLS listeners, e.g. `stratum HTTP: ON (web bound to 0.0.0.0)` | README.md:1276-1278, README.md:1337-1339 |
| 7: `c2pool-ltc`, Log file: `debug.log` in the data directory | src/core/log.cpp:131-133; src/c2pool/main_ltc.cpp:2548-2556 |
| 7: `c2pool-ltc`, Where the output goes: file and console | src/core/log.cpp:124-126 |
| 7: `c2pool-btc`, `c2pool-bip110`, Where the output goes: console (stderr) only: they call only the console `Logger::init()` | src/c2pool/main_btc.cpp:280; src/c2pool/main_bip110.cpp:272; src/core/log.cpp:63-82 |
| 7: `c2pool-bch`, `c2pool-dgb`, `c2pool-dash`, Where the output goes: console only: they set up no log sink of their own (they never call `Logger::init`), and many startup lines are printed straight to the console with `std::cout` | src/core/log.cpp:63, 84; src/c2pool/main_dgb.cpp:2289; src/c2pool/main_dash.cpp:5772 |
| 7: Under systemd, console output lands in the journal (`journalctl -u c2pool-<coin>`). On the non-LTC binaries the dashboard's `/logs/export` answers `# log file not found`, because it reads `<data dir>/debug.log` | src/core/web_server.cpp:9242-9256 |
| 7: Peers. A healthy node shows share-chain peers in `/peer_list` and on the dashboard. On LTC, stratum opens only once peers have delivered shares, so a stratum port that accepts miners is itself a sign the node joined the chain | README.md:1026-1027 |
| 7: For XMR, read the status block: `template=ok`, a template at the Monero tip plus one, and `relay: … ready=` equal to your relay peer count | docs/xmr-lane/RUN-A-NODE.md:457-481 |
| 1, 2.1: newest release tag `v0.2.12.20`, tagged 12 December 2026 | tag `v0.2.12.20` of frstrtr/c2pool (2026-12-12 13:51 +04); still the newest tag on 2026-12-16 |
| 2.1: assets of `v0.2.12.20`: for each of bch, bip110, btc, dash, dgb and ltc a Linux tarball, a macOS dmg and zip, a Windows setup.exe and zip; `SHA256SUMS` and `SHA256SUMS.asc`; no XMR package | Releases page of `v0.2.12.20`, read 2026-12-15 |
| 3.5, 6: public share-chain peer `dash.voidbind.com:8999` for the p2pool-dash compatible chain (stratum 7903); the c2pool Dash share chain (stratum 7913) needs its own `--network-id`, `--prefix` and `--listen` | README.md:57-84; the connect section above |
| 4.1: per-chain values and seed peers of the public voidbind chains | the connect section above |
| 6: resident memory peaks on the voidbind nodes: `c2pool-ltc` 1.9 GiB, `c2pool-btc` 1.9 GiB, `c2pool-bip110` 0.8 GiB, `c2pool-dash` 0.5 GiB, `c2pool-bch` 0.4 GiB, `c2pool-dgb` 0.25 GiB; Dash nodes up a few hours, the others three to five days | `VmHWM` in `/proc/<pid>/status` of each node process, read 2026-12-16 18:53 UTC: ltc 1,980,636 kB (up 2.9 days), btc 1,953,664 kB (2.8 days), bip110 841,976 kB (4.6 days), dash 487,948 kB and 448,332 kB (two nodes, up 2 h and 1 h), bch 400,128 kB (4.7 days), dgb 261,392 kB (2.8 days) |
| 6: `MemoryMax` values 4G (ltc, btc), 2G (others), 6G (LTC with `--ltc-utxo-full`) | rule stated on the page: 2 × the peak above, rounded up to a whole GiB, at least 2G |
| 6: `c2pool-bch` up to `v0.2.12.20` installs no SIGTERM or SIGINT handler | at 1f9e0fce and at tag `v0.2.12.20`: no `SIGTERM`, `SIGINT` or `signal_set` in src/c2pool/main_bch.cpp or src/impl/bch/ outside tests; the only other `signal_set` in src/core is SIGHUP for the TLS certificate reload (src/core/stratum_server.cpp:430, 483 at 1f9e0fce). Changed on master by #2779, see the row above |
| 6: the binaries do not notify systemd | no `sd_notify` or `NOTIFY_SOCKET` in src/ |
| 7: only `c2pool-ltc`, `c2pool-btc` and `c2pool-bip110` set up a log sink; `c2pool-ltc` alone adds a file sink | callers of `Logger::init` in src/: src/c2pool/main_ltc.cpp:959, 2556; src/c2pool/main_btc.cpp:280; src/c2pool/main_bip110.cpp:272; the others are test programs |
| Agent (rn-113 to rn-116, the section "Deploy with an AI agent"): the prompt is the same English text on all five pages; the agent shows each command and asks before `sudo`, opening a port or writing to systemd; the translated pages say it replies in the reader's language | the prompt's own text (rn-116: "Reply in my language", "Rules") |
| Agent: it never needs a private key or seed phrase, only a payout address | docs/FAQ.md:86-90 (c2pool holds no wallet); README.md:298-299, README.md:921-924 (the miner's payout address is the stratum username); README.md:1476 (`--node-owner-address`) |
| Agent 1: coins LTC+DOGE, DASH, BTC, BCH, DGB, BIP110; `<COIN>` = ltc, dash, btc, bch, dgb, bip110 | README.md:181; .github/workflows/release.yml:87 |
| Agent 1: only LTC+DOGE and DASH are in production use; BIP110 is experimental | README.md:149-161 |
| Agent 1: XMR in section 3.7; macOS and Windows packages in section 2.1 | README.md:155; README.md:186-187 |
| Agent 2: Linux packages are x86_64 and need glibc 2.38 or later (Ubuntu 24.04+, Debian 13+); on Ubuntu 22.04 and Debian 11/12, build from source | README.md:185; .github/workflows/release.yml:309; the `v0.2.12.20` assets hold only `linux-x86_64` Linux tarballs (read 2026-12-17) |
| Agent 2: `<MEM>` is the unit's memory cap from section 6 | the section 6 `MemoryMax` rows above |
| Agent 3: tarball, `SHA256SUMS` and `SHA256SUMS.asc` from the newest release on the releases page | README.md:181, README.md:194-198; doc/build-unix.md:9-16 |
| Agent 3: `curl -s https://github.com/frstrtr.gpg \| gpg --import`, `gpg --verify SHA256SUMS.asc SHA256SUMS`, `sha256sum -c --ignore-missing SHA256SUMS` | README.md:199-211 |
| Agent 3: with `--status-fd 1`, the check prints "Good signature" and a `VALIDSIG` line that starts with `99556F8DE6AD66057A1A10EC50AB1379285EFE76`; `sha256sum` prints `<tarball>: OK` | run on 2026-12-17 against the `v0.2.12.20` assets (the newest release that day) with the key file from https://github.com/frstrtr.gpg: `[GNUPG:] VALIDSIG 99556F8DE6AD66057A1A10EC50AB1379285EFE76 2026-12-12 …` and `Good signature`; `c2pool-ltc-0.2.12.20-linux-x86_64.tar.gz: OK`; fingerprint also README.md:199-200 |
| Agent 4: the tarball holds `c2pool-<coin>`, `lib/` and `web-static/` | file list of `c2pool-ltc-0.2.12.20-linux-x86_64.tar.gz`, read 2026-12-17; start.sh:267-270 |
| Agent 4: user `c2pool`, `/opt/c2pool-<COIN>`, `/var/lib/c2pool/<COIN>` owned by the user; the unit lines `Wants=`/`After=network-online.target`, `User=`, `WorkingDirectory=`, `Environment=LD_LIBRARY_PATH=`, `Restart=on-failure`, `MemoryMax=`, `WantedBy=multi-user.target` | the section 6 rows above (start.sh:267-270; ordinary systemd choices; README.md:1584, README.md:1740) |
| Agent 4: `<FLAGS>`, `--data-dir`, `--node-owner-address` and `<MEM>` per coin are those of section 6, with the dashboard bound to 127.0.0.1 | the section 6 rows above; the next row |
| Agent 4: `--http 127.0.0.1:8080` binds the dashboard of btc, bch, dgb and bip110 to one interface; on dash, `--web-host 127.0.0.1` | README.md:1553 (`HOST:PORT` binds one interface); README.md:1741, 1762 (btc); README.md:1785, 1795 (dgb); README.md:1825, 1841 (bch); README.md:1865, 1878 (bip110); README.md:1587, 1705 and src/c2pool/main_dash.cpp:14035, 14599-14600 (dash) |
| Agent 4: STRATUM and P2P ports per coin; bip110 has no share-chain port without `--bip110-sharechain` | the section 3 port rows above (README.md:1564-1575; start.sh:59-98); README.md:1571, README.md:1880-1882 |
| Agent 4: the dash line joins the p2pool-dash compatible share chain; for the c2pool Dash share chain, the README section gives `--network-id`, `--prefix`, `--addnode`, `--listen` and `--stratum` and its ports; Dash has no built-in share-chain seeds, so keep `--addnode` | README.md:57-84; src/c2pool/main_dash.cpp:1809-1810 |
| Agent 4: `c2pool-ltc` binds stratum and dashboard to one address, `--http-host` (default 0.0.0.0) | src/c2pool/main_ltc.cpp:601, 1001, 1392-1394, 2929; src/core/web_server.cpp:15988 (the stratum server takes the web server's bind address); README.md:1288, README.md:1490 |
| Agent 5: open the stratum port to miners, and the share-chain port so that other nodes can reach yours | README.md:109-111 |
| Agent 5: on a VPS, the provider's firewall; on a home machine, a router port forward for outside miners | ordinary networking practice, not from the c2pool source |
| Agent 5: `ssh -L 8080:127.0.0.1:8080` to the node, then http://127.0.0.1:8080/ | README.md:1280 (`ssh -L` as a forwarder on the node host); README.md:2023-2027 (dashboard on port 8080); the command form is ordinary ssh usage, not from the c2pool source |
| Agent 5: check for an active default-deny firewall first; LTC's dashboard listens on every interface (--http-host default 0.0.0.0, shared with stratum) | c2pool src/c2pool/main_ltc.cpp:601, :1001 (--http-host default 0.0.0.0); src/core/web_server.cpp:15988 (stratum binds the same bind_address_) at 1f9e0fce |
| Agent 6: `systemctl daemon-reload`, `systemctl enable --now`, `journalctl -u`; `systemctl disable --now` to stop | the section 6 install commands; ordinary systemd commands |
| Agent 6: the journal shows the coin's block headers syncing | header-sync log lines: src/c2pool/main_ltc.cpp:4018; src/c2pool/main_btc.cpp:1310; src/c2pool/main_bch.cpp:331-333; src/impl/dgb/coin/coin_peer_pool_p2p.hpp:316; src/impl/dash/coin/p2p_client.hpp:6793-6795; src/c2pool/main_bip110.cpp:1354; console output goes to the journal (section 7 rows above) |
| Agent 6: `curl` of http://127.0.0.1:8080/ prints 200 | src/core/http_session.cpp:1494-1498 (`/` serves `loading.html` until the node is ready, then `dashboard.html`); dashboard directory: src/c2pool/main_ltc.cpp:1148, 3203; src/c2pool/main_btc.cpp:3211; src/impl/bch/pool_entrypoint.hpp:1061; src/c2pool/main_dgb.cpp:2637; src/c2pool/main_dash.cpp:2499, 14037; src/c2pool/main_bip110.cpp:1909; both files are in the `v0.2.12.20` package's `web-static/` |
| Agent 6: a `mining.subscribe` line is answered with a result naming `mining.notify` | src/core/stratum_server.cpp:1647-1648, 1845-1859; every binary runs `core::StratumServer`: src/c2pool/main_btc.cpp:3032; src/impl/bch/pool_entrypoint.hpp:935; src/c2pool/main_dgb.cpp:2286; src/c2pool/main_dash.cpp:5769; src/c2pool/main_bip110.cpp:796; src/core/web_server.cpp:15988 (ltc) |
| Agent 6: stratum can lag: LTC waits for shares from share-chain peers, DGB for a share-chain peer, BCH and BIP110 for the headers | the section 4.3 rows above (README.md:1026-1033; src/impl/dgb/stratum_work_gate.hpp:67-72; src/impl/bch/stratum/work_source.cpp:221-229; src/impl/bip110/stratum/work_source.cpp:112-119) |
| Agent 7: `stratum+tcp://<HOST>:<STRATUM>`, username `<PAYOUT_ADDRESS>[.<worker>]`, any password; LTC with a P2SH address: `<LTC_ADDRESS>,<DOGE_ADDRESS>` | the section 5 rows above (doc/build-unix.md:18-19; deploy/DEPLOY.md:213-214; README.md:948; README.md:1065-1078) |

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
