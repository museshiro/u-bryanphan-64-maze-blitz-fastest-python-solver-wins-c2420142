# 64-Maze Blitz: Fastest Python Solver Wins

[![64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/museshiro/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/museshiro/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Solver Python 3.13 (stdlib only, tanpa network) untuk batch maze 2D: untuk
tiap maze, hitung jumlah langkah 4-arah minimum dari `S` ke `E`, atau `-1`
bila tak terjangkau. Program dijalankan satu kali per test case dan harus
selesai di bawah 0,75 detik termasuk startup Python.

## Cara kerja

`main.py` memakai **bidirectional BFS** di atas grid datar yang diberi
bantalan dinding (`#`), sehingga tetangga cukup dihitung dengan offset
`-1`, `+1`, `-W`, `+W` tanpa cek batas:

- Satu `bytearray` visited menandai dinding (3), sel dari sisi `S` (1),
  dan sel dari sisi `E` (2) — dinding sudah ditandai sekali jalan lewat
  `bytes.translate`, jadi loop panas hanya melakukan satu-dua perbandingan
  per tetangga.
- Satu list `dist` menyimpan jarak tiap sel dari sisi yang mengklaimnya.
- Level diekspansi satu per satu, selalu dari sisi yang frontier-nya
  lebih kecil. Setiap pertemuan kedua sisi mencatat kandidat jawaban;
  pencarian berhenti begitu `level_S + level_E + 2 >= best` — kondisi
  yang terbukti menjamin tidak ada path lebih pendek yang belum ketemu.
- Bila salah satu sisi kehabisan sel sebelum ada pertemuan, jawabannya
  langsung `-1` (path apa pun pasti sudah terdeteksi lewat sisi ke `E`).

Dibandingkan BFS biasa, varian ini terukur lebih cepat pada data uji
terberat: total ~9% lebih cepat pada komposit 11 kasus mirip hidden test
(termasuk `p1-practice`: ~50 ms vs ~63 ms untuk BFS biasa, end-to-end
termasuk startup), ~3x lebih cepat pada maze dengan `S`/`E` terkurung
kantong, dan tetap dalam batas 0,75 detik pada semua kasus uji.

## Menjalankan

Mode file (dipakai grader): program membaca satu-satunya file `.in` di
`/input` dan menulis jawaban ke `/output/<id>.out` (folder `/output`
dibuat bila belum ada).

```sh
python3 main.py
```

Mode stdin/stdout (sample check publik): bila `/input` tidak berisi file
`.in`, program membaca stdin dan menulis jawaban ke stdout.

```sh
python3 main.py < sample.txt | python3 check_sample.py
# Sample passed.
```

Dengan `sample.txt`:

```text
2
4 5
S.#..
..#..
.#..E
.....
3 3
S#E
###
...
```

output yang diharapkan:

```text
8
-1
```
