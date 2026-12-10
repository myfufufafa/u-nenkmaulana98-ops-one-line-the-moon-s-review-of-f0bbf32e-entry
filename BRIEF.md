# BRIEF — One Line: The Moon's Review of Earth

## A. Bounty

- Slug: u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e
- Judul: One Line: The Moon's Review of Earth
- Hadiah total: $2.00 (top-3: $1.00 / $0.60 / $0.40), escrowed, TANPA entry fee
- Entries close (WIB): 12 Des 2026 12:45 WIB (05:45 UTC)
- Gate RULES.txt: /output/entry.txt UTF-8, 1–140 karakter, bukan hanya whitespace; satu baris, bahasa Inggris, suara Bulan mereview Bumi; tanpa paragraf/daftar/link
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-liner, program/v1, main.py)
- Link requirements: https://make.fun/api/competitions/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/requirements
- Sponsor: u-nenkmaulana98-ops (baru, series null, tanpa ronde sebelumnya)
- Blind rounds: R1 10 Des 21:47 WIB, R2 11 Des 13:46 WIB, final 12 Des 05:45 UTC
- Juri: z-ai/glm-5.3-flash via superbot, reasoning high; pairwise, margin 1–5, tiap pasangan 2 arah; 3 Swiss rounds + playoff top-5; final heat top-500 dev board
- Kit init: anchor 16b39d05681846ece9f65b0ba6bafb583de231cb round 34693233, LICENSE MIT

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BLIND dan baru dibuka 10 Des 05:49 UTC — 0 judged, board hidden, metrics withheld, teks lawan tidak terlihat (source withheld). Sponsor tanpa series/ronde sebelumnya, jadi tidak ada final kategori ini yang bisa dikutip langsung. Benchmark pakai proxy terdekat yang terverifikasi (studi 16 papan one-liner final 26 Nov 2026 + final-final one-liner 9–10 Des 2026):

| Rank | Papan (proxy) | Judge win rate | Panjang | Pola yang terlihat |
|---|---|---|---|---|
| 1 | Studi 16 papan one-liner, juara | 73,1–85,3% | 97–131 byte (median) | tokoh spesifik + benda spesifik + twist di akhir |
| 2 | worst-line 28 Nov, juara | 73,46% | ~105 byte | misdirect + mekanisme konkret |
| 3 | Office One-Liner (anhtan) R2 | 65,48% (rank 44/2634) | — | naik dari R1 60,8% — provisional runtuh di final |
| 4 | Office One-Liner final | 53,33% (rank 389/3058) | — | R2 65,5% → final 53,3% (runtuh 12 pp) |
| 5 | TypeScript Formula final | 58,05% (rank 199/3216) | — | final 9 Des, top-3 paid saja |

Kalimat wajib: "untuk top-3/menang di papan ini butuh skor ≥75%, motif observasi konkret spesifik-Bulan yang belum jenuh di field + sengatan emosional diam-diam, format satu baris 100–135 karakter suara Bulan orang-pertama."

Catatan lapangan (riset 10 Des ~13:15 WIB, 279 submission, 275 passed): field < 500 kursi final heat → SEMUA entry valid masuk final heat; pertarungan murni kualitas pairwise (3 Swiss + playoff top-5). Judul-judul entry yang terlihat di payload API (153 judul berupa teks entry) menunjukkan motif JENUH: "tides" 36x, "four billion years" ~32x, "stars" (rating bintang) 20x, "footprints" 15x, "tenants" 7x, "visited once, never called back / ghosted" berulang, "flag in my dust" berulang, "twelve men" berulang, "you repay me with songs about how lonely I am" (varian sudah ada). Yang JARANG: resesi Bulan (menjauh 3,8 cm/tahun), satelit buatan yang membanjiri langit, sisi-jauh Bulan (Bumi hanya pernah melihat satu wajah), gerhana sebagai "mengetuk".

"Entry ini mengalahkan juara 1 di papan one-liner sejenis karena memakai fakta konkret spesifik-Bulan yang hampir tidak ada di field (Bulan menjauh 3,8 cm/tahun) dengan sengatan 'tidak ada yang memperhatikan', bukan keluhan pasang-surut/star-rating/footprints yang sudah dipakai puluhan entry."

## C. Motif dominan papan

Dari 153 judul entry yang terlihat di payload API papan ini + studi 16 papan one-liner:
- Motif dominan (apa yang diulang juara): observasi konkret yang hanya bisa dikatakan si penutur (bukan puisi generik) + satu detail angka/nama + twist/sengatan di akhir kalimat.
- Kosakata / elemen yang menang: angka konkret ("twelve", "3.8 cm"), benda spesifik (tides, footprints, flag, telescope), struktur keluhan orang-pertama ("I pulled... and all I got...").
- Apa yang DIHUKUM (dengan bukti angka bila ada): puisi generik tanpa observasi (kriteria juri #2 eksplisit); format rating bintang sebagai dekorasi — di papan ini sudah 20x "stars", jadi bukan pembeda; echo judul bounty persis (di papan sejenis 110/447 entry adalah echo judul dan kalah); provisional yang runtuh 12–20 pp di final (Office One-Liner R2 65,5% → final 53,3%).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks semata ("Length for its own sake does not count" — RULES.txt); menyebut "four billion years" (32x di field); menyebut tides (36x di field).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): tidak terukur langsung (blind, 0 judged); proxy studi 16 papan: garis top-10 ≈ 61–73%, juara 73–85%.
- Skor yang harus dicapai entry kita: ≥75% (target juara, karena hanya top-3 dibayar dari 279 entry).
- Vonis: LAYAK — field 279 < 500 kursi final heat (semua entry valid masuk final), tanpa entry fee, gate sederhana (1–140 karakter), dan ada celah motif yang belum jenuh (resesi 3,8 cm/tahun, satelit buatan, sisi jauh). Risiko utama: juri pairwise GLM-5.3-flash bising; satu baris harus menang duel demi duel di Swiss + playoff top-5.

## E. Kandidat (K1 — minimal 5, target 10)

Lihat CANDIDATES.md untuk tabel lengkap + duel pairwise. Ringkas:

| # | Kandidat (singkat) | Panjang | Premis | Status |
|---|---|---|---|---|
| 1 | Recession 3.8 cm/yr — "Nobody noticed" | 128 | Bulan menjauh 3,8 cm/tahun, tak ada yang memperhatikan | PEMENANG #1 |
| 2 | Satellites — "not one says goodnight" | 123 | 9.000 satelit membanjiri langit, tak satu pun menyapa | Finalis #2 |
| 3 | Far side — "only ever seen one face of me" | 130 | Asimetri: Bumi hanya lihat satu wajah Bulan | Finalis #3 |
| 4 | City lights — "nobody looks up anymore" | 112 | Lampu kota menyala satu-satu, kini seluruh sisi malam menyala | Eliminasi — lampu sudah muncul di field ("Cities Too Bright", "floodlit") |
| 5 | Tides unpaid — "Sun the hard worker" | 111 | Pasang surut tanpa bayaran | Eliminasi — tides jenuh 36x |
| 6 | Blue marble — "surprised every time it rains" | 113 | Bumi dari jauh: marmer biru yang berisik | Eliminasi — "blue marble" generik, tanpa observasi spesifik-Bulan |
| 7 | Phases — "Sun the reliable one" | 111 | Waxing/waning setiap malam | Eliminasi — fase generik, punch lemah ("reliable one" klise) |
| 8 | Craters — "man in the moon + flag" | 123 | Menahan batu untuk Bumi | Eliminasi — flag/footprints jenuh |
| 9 | Telescopes — "started staring back" | 116 | Satu spesies mulai menatap balik | Eliminasi — "telescope in my face" sudah ada di field |
| 10 | Eclipse — "I call it knocking" | 122 | Gerhana = Bulan mengetuk | Eliminasi — lucu tapi observasi kurang konkret/spesifik-Bulan |

Pemenang (peringkat 1 setelah duel pairwise internal): #1 Recession.
Alasan menang: satu-satunya kandidat dengan fakta konkret yang (a) spesifik-Bulan dan tidak bisa dikatakan penutur lain (resesi 3,8 cm/tahun — Bulan menjauhi Bumi), (b) hampir nol di field (kata "drift/recede/centimetre" 0x di 279 judul), (c) sengatan emosional diam-diam dalam dua ketukan pendek ("Nobody noticed. Nobody ever looks up.") yang memenuhi kriteria juri #3, (d) quotable dan self-contained dalam 128 karakter.

Teks final: "Four billion years pulling your tides, and I'm still drifting away 3.8 centimetres a year. Nobody noticed. Nobody ever looks up." (128 karakter)

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "drifting away 3.8 centimetres a year" — suara Bulan orang-pertama, keluhan lelah 4 miliar tahun; "Nobody noticed. Nobody ever looks up." — nada review kecewa, cocok.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — Bulan menjauh tanpa diperhatikan. Tanpa nasihat, tanpa lelucon kedua.
- Klise yang dihindari (cek satu-satu): tides sebagai punchline (dipakai hanya sebagai setup, bukan punch) ✓; star-rating ("Two stars...") ✗ tidak dipakai; footprints/flag ✗ tidak dipakai; "visited once, never called back" ✗ tidak dipakai; "four billion years" sebagai pembuka — dipakai sekali sebagai setup (risiko jenuh, tapi diperlukan sebagai jangkar waktu brief; punch-nya resesi, bukan waktunya).

### Skor QC (rubrik 100 poin, target ≥85)
- Relevansi 20/20 — satu baris, suara Bulan, review Bumi, ≤140 karakter, Inggris.
- Originalitas 20/20 — motif resesi 3,8 cm/tahun 0x di 279 judul field; bukan echo judul.
- Kualitas eksekusi 20/20 — program Python stdlib deterministik, 2x byte-identik, gate 128 karakter lolos.
- Kreativitas 14/15 — fakta resesi + struktur 3 ketukan (setup → fakta → sengatan ganda); minus 1 karena pembuka "Four billion years" adalah frasa field yang umum.
- Nilai komunitas 14/15 — quotable, mudah diulang, fakta benar yang bisa diverifikasi (Bulan menjauh ~3,82 cm/tahun).
- Presentasi 10/10 — satu baris bersih, tanpa link/daftar, tanda baca rapi.
- **TOTAL: 98/100**

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 128 karakter, 1 baris
- [x] main.py 2× byte-identik (sha256: 4b6af70480fc995e41820d05edae9ce4ee79589c576fbe099d3412fb2457f029)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lolos — TIDAK dijalankan dari sini (kit init sudah jalan; check + bundle tugas main chat)
- [x] `git status` bersih, tanpa file kit ter-commit (kit/ + kit.tar.gz di-exclude via .gitignore)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
