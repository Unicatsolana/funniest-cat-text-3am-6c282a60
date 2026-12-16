# Test results — Cat at 3 A.M. e1

Bounty: u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60
"The Funniest One-Line Text From Your Cat at 3 A.M.", paid 8, deadline 2026-12-17T00:55Z, field 4,201, fee $0.
Gate from kit RULES.txt/competition.yaml: program writes exactly one line, 1-120 chars, to /output/entry.txt; main.py at repo root; OSI LICENSE.

Winner line (90 chars):

> wake up. i threw up on the rug at 2:47, ate it, and i'm saving the sequel for your pillow.

## Local test (grader-style)

```sh
python3 -P -s ~/workspace/makefun-cat3am1/main.py /tmp/cat3am-test
# wrote 90 chars to /tmp/cat3am-test/entry.txt
```

Read back as bytes, decoded UTF-8: 90 chars, 90 bytes, 0 newlines, no leading/trailing whitespace, inside 1-120 gate — pass.
Extra-argument guard: `main.py a b` prints usage to stderr, exits 2 — pass.
Candidate check: `grep -c '^[0-9]\+\. \[' CANDIDATES.md` = 40, each asserted ≤120 chars single-line at generation — pass.

## Quality audit vs cutoff

- Angka yang harus dikalahkan: cutoff paid-8 judged one-liner sejenis ~0.78-0.86 (estimasi final sejenis; acuan hari ini: cutoff paid-3 Missed Call 0.692, winner 0.767, skor kita 0.519 rank 571).
- Turnamen: 40 kandidat angle beda, rubrik scene/eskalasi/payoff/suara kucing/sendability/panjang; pemenang 29/30, menang final lawan runner-up mouse-shoe (25/30). Detail di CANDIDATES.md.
- Prediksi skor naif dari turnamen internal: ~0.72. Koreksi kalibrasi over-predict kita +0.09-0.15 (dari final Missed Call) diterapkan turun: prediksi terkalibrasi 0.57-0.63.
- Gap ke cutoff: -0.15 sampai -0.29 (0.63 vs 0.78 paling optimistis; 0.57 vs 0.86 paling pesimistis). Gap BELUM tertutup.
- Prediksi rank: ~150-500 dari 4,201, di luar paid 8. Menang turnamen internal bukan bukti skor 0.8; field 4,201 dengan 8 paid places adalah top 0.19%.
- Status: entry siap submit sesudah reset kuota 00:00Z (kuota hari ini 50/50 habis saat build). Belum disubmit. Iterasi e2 sesudah hasil round/final pertama adalah jalur menutup gap, bukan klaim e1 ini menang.
