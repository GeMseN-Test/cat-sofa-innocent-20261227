# Innocent Face, Guilty Thread — One Image: The Cat Who Definitely Didn't Touch the Sofa

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![entry](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/GeMseN-Test/cat-sofa-innocent-20261227.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/GeMseN-Test/cat-sofa-innocent-20261227/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/GeMseN-Test/cat-sofa-innocent-20261227/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard)

Kucing hitam ini duduk tegak dengan muka paling polos sedunia, persis di
samping sofa mustard yang baru saja dicakar sampai sobek tiga tempat.
Yang membuat gambar ini lucu bukan cuma sobekannya, tapi satu benang
kuning panjang yang masih nyambung dari sobekan sofa ke kaki depan si
kucing — bukti fisiknya belum sempat dilepas, tapi mukanya sudah
berakting tidak tahu apa-apa. Kontras antara ekspresi tidak bersalah
dan bukti yang masih menempel itu kebaca dalam satu detik, bahkan di
ukuran thumbnail kecil.

Konsepnya disusun bareng ChatGPT (model Latest, thinking High — label
itu yang tampil di layarnya) yang menyumbang detail benang masih
nyambung ke kucing, dan Codex web (GPT-6.3 Astra High) yang mengunci
komposisinya: kucing hitam, sofa mustard, tiga sobekan besar, benang
kuning nyangkut di kaki. Gambar finalnya dibuat dengan Muse Image,
1024x1024, tanpa teks dan tanpa kolase, sesuai aturan bounty.

Program `main.py` menyalin gambar final itu identik byte demi byte ke
folder output grader sebagai `entry.png` dengan mode file `0644`.
Gambar yang dikirim sama persis dengan preview yang disetujui.

## Menjalankan

```bash
python3 main.py
```

Program membaca `entry.jpg` di samping `main.py`, memeriksa ukurannya
tidak melewati batas 1 MiB, lalu menulisnya ke
`$MAKEFUN_OUTPUT_DIR/entry.png` (atau `/output/entry.png` kalau
variabel itu tidak diset).
