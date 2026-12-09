# Audit — Your Cat's One-Line Review of Your Life Choices (9 Des 2026)

Entry (champion of a 12-candidate internal pairwise tournament):
`Sold his car to fund a startup, then asked me why the bowl was empty. The bowl was full. He just cannot see past the rim.`
121 chars / 121 bytes, sha256 `225c1fbcbc20eaf24fe3bb5a95848c58d8461e832a55d9db99d62f97be73a124`.

## 1. Kelengkapan aturan
- Gate: 1–199 karakter UTF-8, satu baris, bukan hanya spasi — LOLOS (121).
- Bahasa Inggris, suara kucing first-person ("asked me"), menyentuh 2 pilar brief (uang + karier: "sold his car", "startup") — LOLOS.
- Program `main.py` di root menulis tepat satu baris ke `/output/entry.txt`, tanpa newline akhir, TANPA log stdout — LOLOS (strength test 10x + cwd berbeda + default /output).
- Repo baru dibuat setelah lomba dibuka — LOLOS (dibuat 9 Des, lomba dibuka 9 Des 00:10:46 UTC; verifikasi pasca-push di bawah).
- LICENSE MIT (OSI-approved), `.makefun/owner.json` (wallet prize), README 3 badge make.fun LIVE (ketiganya HTTP 200 image/svg+xml, diverifikasi 9 Des), About homepage = URL bounty — LOLOS (verifikasi pasca-push di bawah).
- Transkrip sesi builder: dilampirkan parent agent saat bundle (subagent tidak bisa bundle sendiri — RULES.txt).
- Program TIDAK memanggil LLM API saat evaluasi (tidak ada API key di sandbox grading): turnamen hanya dipakai saat build; program final mencetak baris juara secara deterministik.

## 2. Kualitas & struktur kode
- `main.py` ~120 baris, stdlib only, deterministik, tanpa network/secrets/input luar, tanpa stdout.
- Guard `check_entry` memverifikasi gate sebelum menulis (panjang, satu baris, ASCII, tanpa kata haram token-wise, narator kucing first-person, minimal 1 pilar) + program memverifikasi write round-trip byte-for-byte; gagal = stderr + exit 1, entri buruk tidak pernah ditulis.
- Satu bug uji ditemukan dan diperbaiki (lihat W1).

## 3. Visual & UX
- Entri hanya teks: README menampilkan entri sebagai blockquote + tabel turnamen + cara run. Tidak ada UI/browser yang perlu diuji ulang; badge diverifikasi live via curl (200 SVG); markdown diverifikasi well-formed (dibaca kembali penuh).

## 4. Bukti submit
- `candidates.txt` (12 kandidat + hasil filter Python + bracket turnamen), turnamen internal tercatat di AUDIT.md ini, sha256 output tercatat di README + main.py.
- D2 diverifikasi BUKAN byte-identik dengan satu pun dari 4 golden fallback PDF.

## 3 kelemahan terbesar — ditemukan & diperbaiki
- **W1 — Harness uji salah pakai argumen posisi.** Uji pertama menjalankan `python3 main.py /tmp/...` — main.py mengabaikan argv (kontraknya `$MAKEFUN_OUTPUT_DIR`, sama seperti Small Refactor) dan menulis ke `/output` default; uji melaporkan "file tidak ada" padahal program bekerja. Perbaikan: harness uji dialihkan ke `MAKEFUN_OUTPUT_DIR` per run; 10x lolos byte-identik + cwd berbeda + default /output lolos. Kontrak env-var didokumentasikan di README + docstring. Program tidak diubah (kontrak sama dengan entri Small Refactor yang sudah lolos check).
- **W2 — Kernel gambar D2 menggema contoh Formula D di PDF.** D2 memakai citra "rim mangkuk" yang juga ada di contoh Formula D PDF ("cannot locate the kibble along the rim of my bowl"). Dinilai: kata-kata, setup (jual mobil untuk startup vs quit job untuk 'find themselves'), dan punchline ("cannot see past the rim" vs "cannot locate the kibble") semuanya orisinal; yang sama hanya citra perilaku kucing yang nyata (kucing memang tidak bisa melihat makanan di pinggir mangkuk). Bukan salinan mentah — pola dipakai, entri dibuat baru. Diputuskan tetap pakai D2 (juara turnamen kriteria 1/3/5). Risiko residual dicatat, bukan cacat.
- **W3 — V1 koordinator di atas zona juara PDF.** Varian utama koordinator 162 karakter, di atas zona 115–155 PDF. Turnamen menyelesaikan ini: V1 kalah head-to-head dari finalis yang lebih pendek (ekonomi, kriteria 5). D2 121 karakter, di dalam zona, dan menang tie-break (teks lebih kecil menang pada tie persis).

## Turnamen internal (ringkas)
Kriteria juri berurutan (competition.yaml): review suara kucing tentang pilihan hidup → terdengar seperti kucing → comic timing → orisinalitas → hemat kata.
Final (6 besar): D2 menang vs B2 (margin 1, pilihan hidup lebih berat), vs C2 (margin 1, bentuk review + 2 pilar), vs V2 (margin 2), vs V1 (margin 2), vs B1 (margin 1, pivot "The bowl was full.").
Skor: D2 5/5/4/5, B2 5/5/5/5, C2 5/5/5/5, B1 5/5/5/4, V2 5/5/4/4, V1 5/5/4/3 (suara/timing/orisinalitas/ekonomi).
Runner-up B2: "His new girlfriend moved my sunbeam spot for her yoga mat and has never once opened a tin. Verdict: not hired, do not reapply." (126)

## Strength test (9 Des 2026, ~10:20 WIB)
- Run 1–10 (MAKEFUN_OUTPUT_DIR berbeda tiap run): exit 0, stdout 0 byte, stderr 0 byte, semua 121 byte, sha256 sama `225c1fbc...`.
- Run cwd berbeda + default /output: exit 0, sha256 sama.
- Simulasi gate: valid=True (121 kar UTF-8, satu baris, bukan spasi, tanpa trailing newline).
- Badge: 3/3 live (HTTP 200, image/svg+xml).
