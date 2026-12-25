"""Membuat semua halaman situs Heran Dikit: python buat_situs.py [/subfolder/]
Ubah teks di berkas ini, lalu jalankan lagi. Argumen hanya dipakai halaman 404."""
import sys
from pathlib import Path
D = Path(__file__).resolve().parent
ROOT = sys.argv[1] if len(sys.argv) > 1 else "/herandikit/"
TGL, DATE = "25 Desember 2026", "25 December 2026"
APP = "Heran Dikit Publisher"
YT = "https://www.youtube.com/channel/UCLUgyeOvXFa3AyYvgiqsD-A"
IG, TT, FB = "https://www.instagram.com/herandikit", "https://www.tiktok.com/@herandikit", "https://www.facebook.com/herandikit"
VID = "https://www.youtube.com/watch?v=ZsGzKJZZchY"
MENU = [("tentang.html", "Tentang"), ("aplikasi.html", "Aplikasi"), ("kontak.html", "Kontak"),
        ("privasi.html", "Kebijakan Privasi"), ("ketentuan.html", "Ketentuan Layanan")]
FOOT = MENU + [("hapus-data.html", "Penghapusan Data")]
def a(u, t): return f'<a href="{u}">{t}</a>'

CSS = """:root{color-scheme:light;--k:#ffd700;--h:#111;--p:#fff;--c:#f7e8cc;--m:#d9143a}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:16px}
body{margin:0;background:var(--p);color:var(--h);font:500 17px/1.6 Montserrat,"Segoe UI",sans-serif;overflow-x:clip}
h1,h2,h3{font-family:Anton,Impact,"Arial Narrow",sans-serif;font-weight:400;line-height:1.12;margin:0;text-wrap:balance}
h1{font-size:clamp(38px,6vw,68px)}h2{font-size:clamp(28px,3.6vw,42px)}h3{font-size:22px}
a{color:inherit;text-underline-offset:3px}a:focus-visible{outline:3px solid var(--m);outline-offset:3px}
img{max-width:100%;display:block}
.band{padding:clamp(36px,5vw,72px) max(5vw,20px)}.in{max-width:1160px;margin:auto}
header{background:var(--h);color:#fff}header .in{display:flex;flex-wrap:wrap;align-items:center;gap:4px 28px;padding:10px 0}
header{padding:0 max(5vw,20px)}.nama{font:400 25px/1 Anton,Impact,sans-serif;text-decoration:none;margin-right:auto;padding:10px 0}.nama b{font-weight:400;color:var(--k)}
nav{display:flex;flex-wrap:wrap;gap:0 22px}nav a{font-size:15px;font-weight:600;padding:9px 0;text-decoration:none}nav a:hover,nav [aria-current]{color:var(--k);text-decoration:underline}
.hero{background:var(--k);padding-top:0;padding-bottom:0}.hero .in{display:grid;grid-template-columns:1.15fr 1fr;gap:24px;align-items:end}
.hero .t{padding:clamp(36px,6vw,84px) 0;align-self:center}.hero p{font-size:19px;max-width:34em}.hero img{width:min(100%,470px);margin:28px auto 0}
.btn{display:inline-block;background:var(--h);color:#fff;font-weight:700;padding:13px 22px;text-decoration:none;margin:8px 10px 0 0}.btn:hover{background:var(--m)}.btn.g{background:none;color:var(--h);box-shadow:inset 0 0 0 3px var(--h)}.btn.g:hover{background:#fff}
.gelap{background:var(--h);color:#fff}.gelap h2{color:var(--k)}.krem{background:var(--c)}
.tanya{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:0 40px}
.tanya a{display:flex;gap:16px;padding:12px 0;border-bottom:1px solid #444;text-decoration:none;font-weight:600}.tanya a:hover{color:var(--k)}.tanya span{color:var(--k);width:3.2em;flex:none;font-variant-numeric:tabular-nums}
.tiga{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:28px 44px;margin-top:28px}.tiga p{margin:8px 0 0}
.judul{background:var(--k)}.judul p{margin:12px 0 0;max-width:42em}.teks{max-width:760px;margin:auto}.teks h2{margin:52px 0 0}.teks h3{margin:30px 0 0}.teks h2+p,.teks h3+p{margin-top:10px}.teks li{margin:7px 0}
.lang{font-weight:700}.en{border-top:6px solid var(--h);margin-top:64px;padding-top:4px}
footer{background:var(--h);color:#fff}footer .in{display:flex;flex-wrap:wrap;gap:20px 48px;justify-content:space-between}footer p{margin:0;max-width:30em;font-size:15px}footer nav{max-width:560px}
@media(max-width:720px){.hero .in{grid-template-columns:1fr}.hero .t{padding-bottom:0}.hero img{width:290px}header .in{padding-bottom:12px}nav{gap:0 18px}}
"""

def page(name, title, desc, body, base=""):
    link = lambda items: "".join(f'<a href="{base}{u}"{" aria-current=page" if u == name else ""}>{t}</a>' for u, t in items)
    html = f"""<!doctype html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="icon" href="{base}aset/ikon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Montserrat:wght@500;600;700&display=swap"><link rel="stylesheet" href="{base}gaya.css"></head><body>
<header><div class="in"><a class="nama" href="{base or './'}">HERAN <b>DIKIT</b></a><nav aria-label="Menu utama">{link(MENU)}</nav></div></header>
<main>{body}</main>
<footer class="band"><div class="in"><p>Heran Dikit, channel edukasi berbahasa Indonesia. Dikit-dikit, kenapa ya?<br><br>{a(YT,'YouTube')} · {a(IG,'Instagram')} · {a(TT,'TikTok')} · {a(FB,'Facebook')}</p><nav aria-label="Menu bawah">{link(FOOT)}</nav></div></footer>
</body></html>
"""
    (D / name).write_text(html, encoding="utf-8", newline="\n")

def doc(name, title, desc, lead, body):
    page(name, f"{title} | Heran Dikit", desc, f'<section class="band judul"><div class="in"><h1>{title}</h1><p>{lead}</p></div></section><section class="band"><div class="teks">{body}</div></section>')

BAB = """0:00 Kelihatan kayak hutan
0:28 Sawit itu pohon atau bukan?
2:17 Sawit asalnya dari mana?
2:56 Sawit ada berapa jenis?
3:44 Ada apa di dalam tubuh sawit?
4:56 Siapa mak comblang bunga sawit?
5:56 Kok satu buah bisa jadi dua minyak?
7:10 Kenapa buahnya harus buru-buru diolah?
7:50 Gimana buah sawit jadi minyak?
9:05 Minyak sawit dipakai buat apa saja?
9:38 Berapa banyak hutan yang jadi kebun sawit?
10:14 Hijau, tapi kok sepi?
11:06 Ke mana perginya air hujan?
12:14 Kenapa sawit di lahan gambut jadi masalah?
12:56 Limbah pabrik sawit ke mana?
13:33 Kesimpulan""".splitlines()
def bab(b):
    t, j = b.split(" ", 1); m, s = map(int, t.split(":"))
    return f'<li><a href="{VID}&amp;t={m*60+s}s"><span>{t}</span>{j}</a></li>'

page("index.html", "Heran Dikit: Dikit-dikit, kenapa ya?", "Channel edukasi berbahasa Indonesia tentang alam, sejarah, dan isu yang lagi ramai, sekaligus rumah aplikasi Heran Dikit Publisher.", f"""
<section class="band hero"><div class="in"><div class="t"><h1>Dikit-dikit, kenapa ya?</h1>
<p>Heran Dikit membedah pertanyaan soal alam, hewan, tumbuhan, sejarah, sampai isu yang lagi ramai di Indonesia. Bahasanya santai, risetnya serius.</p>
<a class="btn" href="{VID}">Tonton video terbaru</a><a class="btn g" href="{YT}">Buka channel YouTube</a></div>
<img src="aset/maskot.webp" width="670" height="940" alt="Maskot Heran Dikit: anak berhoodie kuning yang sedang berpikir dengan tanda tanya merah di atas kepalanya"></div></section>
<section class="band gelap"><div class="in"><h2>Sama-Sama Hijau, Kok Sawit Bisa Merusak Hutan?</h2><p>Video lengkap 14 menit. Pilih pertanyaan yang bikin kamu heran, videonya langsung mulai dari situ.</p><ul class="tanya">{''.join(map(bab, BAB))}</ul></div></section>
<section class="band"><div class="in"><h2>Gimana cara kami mencari jawabannya?</h2><div class="tiga">
<div><h3>Cari datanya</h3><p>Setiap topik dimulai dari penelitian, data, dan lembaga yang bisa ditelusuri. Sumber utamanya ditulis di deskripsi video.</p></div>
<div><h3>Cek dua sisi</h3><p>Kami mencari bukti yang mendukung dan yang membantah, bukan cuma yang cocok dengan dugaan awal.</p></div>
<div><h3>Akui kalau belum pasti</h3><p>Kalau jawabannya memang belum pasti, kami bilang terus terang.</p></div></div></div></section>
<section class="band krem"><div class="in"><h2>Apa itu {APP}?</h2><div class="tiga">
<p>{APP} adalah aplikasi desktop yang dipakai pengelola Heran Dikit untuk mengunggah video, menjadwalkan tayangan, menyunting judul dan deskripsi, serta membaca statistik di akun media sosial Heran Dikit sendiri.</p>
<p lang="en">{APP} is a desktop application used by the Heran Dikit team to upload videos, schedule releases, edit titles and descriptions, and read performance statistics on Heran Dikit's own social media accounts.</p></div>
<p>{a('aplikasi.html','Cara kerja aplikasi')} · {a('privasi.html','Kebijakan Privasi')} · {a('ketentuan.html','Ketentuan Layanan')} · {a('hapus-data.html','Penghapusan Data')}</p></div></section>""")

doc("tentang.html", "Tentang Heran Dikit", "Siapa Heran Dikit, topik yang dibahas, dan cara risetnya.", "Channel buat kamu yang sering heran sama hal-hal kecil di sekitar.", f"""
<h2>Kami bahas apa saja?</h2><p>Pernah kepikiran nggak, sawit itu sebenarnya pohon atau bukan? Kenapa habis hujan masih bisa kekeringan? Pertanyaan seperti itulah yang kami bedah: alam, hewan, tumbuhan, sejarah, sampai isu yang lagi ramai di Indonesia.</p>
<h2>Seperti apa videonya?</h2><p>Ada video panjang buat yang mau paham sampai akar, ada Shorts buat yang herannya cuma sebentar. Semuanya berbahasa Indonesia.</p>
<h2>Dari mana sumbernya?</h2><p>Sumber utama serta kredit foto dan klip ditulis di deskripsi video. Sebagian gambar dibuat dengan bantuan AI dan narasi memakai kloning suara; keterangannya juga ada di deskripsi video terkait.</p>
<h2>Menemukan kesalahan?</h2><p>Beri tahu kami lewat {a('kontak.html','halaman kontak')} atau komentar di videonya, sebaiknya dengan sumber yang bisa kami cek.</p>""")

doc("aplikasi.html", APP, "Fungsi, izin akses, dan cara kerja aplikasi Heran Dikit Publisher.", "Satu alat untuk mengelola video Heran Dikit di beberapa platform.", f"""
<p class="lang">{a('#english','Read in English')}</p>
<h2>Apa fungsinya?</h2><ul><li>Mengunggah video beserta judul, deskripsi, tag, dan thumbnail</li><li>Menjadwalkan waktu tayang</li><li>Menyunting judul, deskripsi, dan pengaturan postingan sesuai kemampuan tiap platform</li><li>Menampilkan daftar postingan dan statistik seperti jumlah tayangan, waktu tonton, suka, komentar, dan pelanggan</li></ul>
<h2>Siapa yang memakainya?</h2><p>Hanya pengelola Heran Dikit, untuk akun milik Heran Dikit. Aplikasi ini tidak membuka pendaftaran pengguna dan tidak meminta penonton untuk login.</p>
<h2>Bagaimana cara kerjanya?</h2><ol><li>Pengelola login dan memberi izin di halaman resmi platform. Aplikasi tidak pernah meminta kata sandi.</li><li>Token akses disimpan di komputer pengelola.</li><li>Pengelola memilih video dan memeriksa pratinjau. Tidak ada yang dikirim sebelum pengelola menyetujuinya.</li><li>Aplikasi mengirim video langsung ke platform lewat API resminya.</li></ol>
<h2>Platform apa yang didukung?</h2><ul><li><b>YouTube:</b> sudah dipakai, lewat YouTube API Services</li><li><b>Instagram dan Facebook:</b> sedang disiapkan, lewat Meta Graph API</li><li><b>TikTok:</b> direncanakan, lewat TikTok for Developers</li></ul>
<p>Data yang diakses dijelaskan di {a('privasi.html','Kebijakan Privasi')}.</p>
<div class="en" lang="en" id="english"><h2>What does {APP} do?</h2><p>It is a desktop application that lets the Heran Dikit team:</p><ul><li>upload videos with their titles, descriptions, tags and thumbnails;</li><li>schedule release times;</li><li>edit titles, descriptions and post settings where the platform allows it;</li><li>view their posts and statistics such as views, watch time, likes, comments and subscribers.</li></ul>
<h2>Who uses it?</h2><p>Only the Heran Dikit team, for accounts owned by Heran Dikit. There is no public sign-up, and viewers are never asked to log in.</p>
<h2>How does it work?</h2><ol><li>The operator signs in and grants permission on the platform's official page. The app never asks for a password.</li><li>The access token is stored on the operator's computer.</li><li>The operator selects a video and reviews a preview. Nothing is sent before the operator approves it.</li><li>The app sends the video directly to the platform through its official API.</li></ol>
<h2>Supported platforms</h2><ul><li><b>YouTube:</b> in use, through YouTube API Services</li><li><b>Instagram and Facebook:</b> in preparation, through the Meta Graph API</li><li><b>TikTok:</b> planned, through TikTok for Developers</li></ul><p>See the {a('privasi.html#english','Privacy Policy')} for the data involved.</p></div>""")

doc("kontak.html", "Kontak", "Cara menghubungi Heran Dikit.", "Pertanyaan, koreksi, kredit karya, atau permintaan soal data.", f"""
<h2>Lewat mana menghubungi kami?</h2><p>Kirim pesan langsung ke akun resmi Heran Dikit:</p><ul><li>{a(IG,'Instagram @herandikit')}</li><li>{a(FB,'Facebook @herandikit')}</li></ul>
<h2>Mau menanyakan data atau privasi?</h2><p>Awali pesan dengan kata "Privasi". Untuk penghapusan data, ikuti langkah di halaman {a('hapus-data.html','Penghapusan Data')}. Jangan kirim kata sandi, kode verifikasi, atau token akses.</p>
<h2>Pemilik foto atau klip?</h2><p>Sebutkan judul video, menit kemunculannya, dan tautan ke karya aslinya supaya kami bisa cepat mengecek.</p>
<div class="en" lang="en" id="english"><h2>Contact us</h2><p>Send a direct message to our official {a(IG,'Instagram')} or {a(FB,'Facebook')} account. For privacy questions, start your message with "Privacy". Never send passwords, verification codes or access tokens.</p></div>""")

GP, YTOS = "https://policies.google.com/privacy", "https://www.youtube.com/t/terms"
REV, LU = "https://security.google.com/settings/security/permissions", "https://developers.google.com/terms/api-services-user-data-policy"
doc("privasi.html", "Kebijakan Privasi", "Data yang diakses, disimpan, dan dibagikan oleh situs Heran Dikit dan aplikasi Heran Dikit Publisher.", f"Berlaku sejak {TGL} untuk situs ini dan aplikasi {APP}.", f"""
<p class="lang">{a('#english','Read in English')}</p>
<p>Heran Dikit ("kami") mengelola situs ini dan aplikasi {APP}. Aplikasi hanya dipakai pengelola Heran Dikit untuk akun milik Heran Dikit. Kami tidak mengumpulkan data login penonton.</p>
<h2>1. Data yang diakses aplikasi</h2><p>Setelah pemilik akun memberi izin, aplikasi dapat mengakses:</p><ul>
<li><b>YouTube:</b> nama dan ID channel, daftar video, judul, deskripsi, tag, status privasi, jadwal, serta statistik channel dan video. Aplikasi memakai YouTube API Services.</li>
<li><b>Instagram dan Facebook:</b> nama dan ID akun atau Halaman, daftar postingan, keterangan, serta insight akun dan postingan.</li>
<li><b>TikTok, jika sudah dihubungkan:</b> profil dasar, statistik akun, dan daftar video.</li>
<li><b>Token akses</b> yang diterbitkan platform. Kami tidak menerima kata sandi.</li></ul>
<h2>2. Penggunaan data</h2><p>Data hanya dipakai untuk mengunggah, menjadwalkan, menyunting, dan menampilkan postingan serta statistik akun Heran Dikit. Kami tidak memakainya untuk iklan bertarget, tidak menjualnya, dan tidak memakainya untuk melatih model AI umum.</p>
<h2>3. Penyimpanan dan keamanan</h2><p>Token akses dan catatan unggahan, seperti ID dan judul video, disimpan di komputer pengelola. Kami tidak memiliki server atau basis data pengguna. Data dikirim ke platform melalui koneksi terenkripsi (HTTPS).</p>
<h2>4. Pihak yang menerima data</h2><ul><li><b>Platform tujuan</b> (Google/YouTube, Meta, atau TikTok) menerima video dan informasi postingan yang dikirim pengelola.</li><li><b>Asisten AI:</b> pengelola dapat menjalankan aplikasi dengan bantuan Claude dari Anthropic. Data channel dan statistik yang ditampilkan aplikasi dapat ikut diproses layanan itu untuk mengerjakan perintah pengelola.</li><li><b>Pihak berwenang,</b> jika diwajibkan hukum.</li></ul>
<h2>5. Masa simpan dan penghapusan</h2><p>Token disimpan selama akses masih dipakai. Setelah izin dicabut atau ada permintaan penghapusan yang sah, kami menghapus token dan data terkait paling lambat 7 hari kalender. Caranya ada di {a('hapus-data.html','Penghapusan Data')}. Akses Google juga bisa dicabut kapan saja di {a(REV,'halaman izin keamanan Google')}.</p>
<h2>6. Data dari Google dan YouTube</h2><p>Penggunaan informasi yang diterima dari API Google mengikuti {a(LU,'Google API Services User Data Policy')}, termasuk persyaratan Limited Use. Lihat juga {a(GP,'Kebijakan Privasi Google')} dan {a(YTOS,'Persyaratan Layanan YouTube')}.</p>
<h2>7. Data pengunjung situs</h2><p>Kami tidak memasang cookie, formulir, atau alat analitik di situs ini. Situs dihosting di GitHub Pages dan memuat huruf dari Google Fonts, jadi kedua layanan itu dapat mencatat alamat IP dan informasi teknis browser. Lihat {a('https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement','pernyataan privasi GitHub')} dan {a(GP,'Kebijakan Privasi Google')}. Tautan ke media sosial tunduk pada kebijakan platform masing-masing.</p>
<h2>8. Anak-anak</h2><p>Aplikasi ini tidak ditujukan untuk anak-anak dan kami tidak dengan sengaja mengumpulkan data mereka.</p>
<h2>9. Perubahan dan kontak</h2><p>Perubahan kebijakan ditayangkan di halaman ini dengan tanggal baru. Pertanyaan atau keluhan soal privasi bisa dikirim lewat {a('kontak.html','halaman kontak')}.</p>
<div class="en" lang="en" id="english"><h2>Privacy Policy</h2><p>Effective {DATE}. Heran Dikit ("we") operates this website and the {APP} application. The app is used only by the Heran Dikit team for accounts owned by Heran Dikit. We do not collect login data from viewers.</p>
<h3>1. Data the app accesses</h3><p>After the account owner grants permission, the app may access:</p><ul><li><b>YouTube:</b> channel name and ID, video list, titles, descriptions, tags, privacy status, schedules, and channel and video statistics. The app uses YouTube API Services.</li><li><b>Instagram and Facebook:</b> account or Page name and ID, post list, captions, and account and post insights.</li><li><b>TikTok, once connected:</b> basic profile, account statistics and video list.</li><li><b>Access tokens</b> issued by the platforms. We never receive passwords.</li></ul>
<h3>2. How data is used</h3><p>Only to upload, schedule, edit and display posts and statistics for Heran Dikit's accounts. We do not use it for targeted advertising, sell it, or use it to train generalized AI models.</p>
<h3>3. Storage and security</h3><p>Access tokens and upload records, such as video IDs and titles, are stored on the operator's computer. We run no server or user database. Data is sent to platforms over encrypted connections (HTTPS).</p>
<h3>4. Who receives data</h3><ul><li><b>The destination platform</b> (Google/YouTube, Meta or TikTok) receives the videos and post details sent by the operator.</li><li><b>AI assistant:</b> the operator may run the app with the help of Claude by Anthropic. Channel data and statistics displayed by the app may be processed by that service to carry out the operator's instructions.</li><li><b>Authorities,</b> where required by law.</li></ul>
<h3>5. Retention and deletion</h3><p>Tokens are kept while access is in use. After permission is revoked or a valid deletion request is received, we delete tokens and related data within 7 calendar days. See {a('hapus-data.html#english','Data Deletion')}. Google access can also be revoked at any time on the {a(REV,'Google security permissions page')}.</p>
<h3>6. Google and YouTube data</h3><p>Our use and transfer of information received from Google APIs adheres to the {a(LU,'Google API Services User Data Policy')}, including the Limited Use requirements. See also the {a(GP,'Google Privacy Policy')} and the {a(YTOS,'YouTube Terms of Service')}.</p>
<h3>7. Website visitors</h3><p>We place no cookies, forms or analytics on this website. It is hosted on GitHub Pages and loads typefaces from Google Fonts, so both services may log IP addresses and technical browser information.</p>
<h3>8. Children</h3><p>The app is not directed to children and we do not knowingly collect their data.</p>
<h3>9. Changes and contact</h3><p>Changes are published on this page with a new date. Send privacy questions or complaints through our {a('kontak.html#english','contact page')}.</p></div>""")

META, TTT = "https://developers.facebook.com/terms/", "https://www.tiktok.com/legal/terms-of-service"
doc("ketentuan.html", "Ketentuan Layanan", "Ketentuan penggunaan situs Heran Dikit dan aplikasi Heran Dikit Publisher.", f"Berlaku sejak {TGL} untuk situs ini dan aplikasi {APP}.", f"""
<p class="lang">{a('#english','Read in English')}</p>
<h2>1. Persetujuan</h2><p>Dengan memakai situs ini atau {APP}, Anda menyetujui ketentuan ini dan {a('privasi.html','Kebijakan Privasi')} kami.</p>
<h2>2. Penggunaan aplikasi</h2><p>Aplikasi hanya boleh dipakai oleh pengelola yang diberi wewenang, untuk akun yang mereka miliki atau kelola secara sah. Pengguna bertanggung jawab atas konten yang diunggah, termasuk hak cipta dan izin penggunaannya.</p>
<h2>3. Ketentuan platform</h2><p>Dengan menggunakan fitur YouTube di aplikasi ini, Anda setuju untuk terikat pada {a(YTOS,'Persyaratan Layanan YouTube')}. Fitur Instagram dan Facebook juga tunduk pada {a(META,'Ketentuan Platform Meta')}, dan fitur TikTok pada {a(TTT,'Ketentuan Layanan TikTok')}.</p>
<h2>4. Larangan</h2><p>Dilarang memakai aplikasi untuk spam, konten yang melanggar hukum, pelanggaran hak orang lain, atau usaha mengakali batas dan aturan platform.</p>
<h2>5. Konten Heran Dikit</h2><p>Nama, logo, maskot, dan video Heran Dikit tidak boleh dipakai ulang tanpa izin, kecuali diperbolehkan hukum. Materi pihak ketiga tetap mengikuti lisensi pemiliknya.</p>
<h2>6. Ketersediaan dan tanggung jawab</h2><p>Situs dan aplikasi disediakan sebagaimana adanya. Platform dapat mengubah atau menghentikan API mereka sewaktu-waktu. Sejauh diizinkan hukum, kami tidak bertanggung jawab atas kerugian akibat gangguan layanan pihak ketiga. Konten video bersifat edukasi umum, bukan nasihat profesional.</p>
<h2>7. Penghentian akses</h2><p>Pemilik akun dapat mencabut izin aplikasi kapan saja lewat pengaturan platform. Langkahnya ada di {a('hapus-data.html','Penghapusan Data')}.</p>
<h2>8. Hukum, perubahan, dan kontak</h2><p>Ketentuan ini mengikuti hukum Republik Indonesia. Perubahan ditayangkan di halaman ini dengan tanggal baru. Pertanyaan bisa dikirim lewat {a('kontak.html','halaman kontak')}.</p>
<div class="en" lang="en" id="english"><h2>Terms of Service</h2><p>Effective {DATE}.</p>
<h3>1. Acceptance</h3><p>By using this website or {APP}, you agree to these terms and our {a('privasi.html#english','Privacy Policy')}.</p>
<h3>2. Use of the app</h3><p>Only authorized operators may use the app, for accounts they own or lawfully manage. Users are responsible for the content they upload, including copyright and permissions.</p>
<h3>3. Platform terms</h3><p>By using the YouTube features of this app, you agree to be bound by the {a(YTOS,'YouTube Terms of Service')}. Instagram and Facebook features are also subject to the {a(META,'Meta Platform Terms')}, and TikTok features to the {a(TTT,'TikTok Terms of Service')}.</p>
<h3>4. Prohibited use</h3><p>Do not use the app for spam, unlawful content, infringement of others' rights, or circumventing platform limits and rules.</p>
<h3>5. Heran Dikit content</h3><p>The Heran Dikit name, logo, mascot and videos may not be reused without permission, except as allowed by law. Third-party materials remain under their owners' licenses.</p>
<h3>6. Availability and liability</h3><p>The website and app are provided as is. Platforms may change or discontinue their APIs at any time. To the extent permitted by law, we are not liable for losses caused by third-party service disruptions. Our videos are general education, not professional advice.</p>
<h3>7. Ending access</h3><p>Account owners may revoke the app's permission at any time in the platform's settings. See {a('hapus-data.html#english','Data Deletion')}.</p>
<h3>8. Law, changes and contact</h3><p>These terms are governed by the laws of the Republic of Indonesia. Changes are published on this page with a new date. Questions can be sent through our {a('kontak.html#english','contact page')}.</p></div>""")

doc("hapus-data.html", "Penghapusan Data", "Cara mencabut akses Heran Dikit Publisher dan meminta penghapusan data.", f"Cara mencabut akses {APP} dan meminta datanya dihapus.", f"""
<p class="lang">{a('#english','Read in English')}</p>
<h2>1. Cabut akses aplikasi</h2><ul><li><b>Google dan YouTube:</b> buka {a(REV,'halaman izin keamanan Google')}, pilih {APP}, lalu hapus aksesnya.</li><li><b>Facebook dan Instagram:</b> buka pengaturan akun Facebook, cari "Aplikasi dan Situs Web" atau "Integrasi Bisnis", pilih {APP}, lalu hapus.</li><li><b>TikTok:</b> buka pengaturan keamanan dan izin, cari daftar izin aplikasi, pilih {APP}, lalu hapus aksesnya.</li></ul><p>Letak menu bisa berubah mengikuti pembaruan platform.</p>
<h2>2. Minta penghapusan data</h2><p>Kirim pesan lewat {a('kontak.html','halaman kontak')} dengan kata "Hapus data", lalu sebutkan platform dan nama akun yang dihubungkan. Kirim dari akun tersebut supaya kepemilikannya bisa kami cek.</p>
<h2>3. Yang kami hapus</h2><p>Kami menghapus token akses dan catatan akun yang tersimpan di komputer pengelola paling lambat 7 hari kalender, lalu mengabari Anda lewat pesan yang sama.</p><p>Postingan yang sudah tayang tetap ada di platform sampai pemilik akun menghapusnya di sana.</p>
<div class="en" lang="en" id="english"><h2>Data Deletion</h2><h3>1. Revoke access</h3><ul><li><b>Google and YouTube:</b> open the {a(REV,'Google security permissions page')}, select {APP} and remove access.</li><li><b>Facebook and Instagram:</b> in your Facebook account settings, find "Apps and Websites" or "Business Integrations", select {APP} and remove it.</li><li><b>TikTok:</b> in security and permissions settings, find the app permissions list, select {APP} and remove access.</li></ul>
<h3>2. Request deletion</h3><p>Send a message through our {a('kontak.html#english','contact page')} with the words "Delete data", naming the platform and the connected account. Send it from that account so we can confirm ownership.</p>
<h3>3. What we delete</h3><p>We delete access tokens and account records stored on the operator's computer within 7 calendar days and confirm in the same conversation. Published posts stay on the platform until the account owner deletes them there.</p></div>""")

page("404.html", "Halaman tidak ditemukan | Heran Dikit", "Halaman tidak ditemukan.", f'<section class="band judul"><div class="in"><h1>Lho, halamannya ke mana?</h1><p>Alamatnya mungkin salah ketik atau halamannya sudah dipindah.</p><a class="btn" href="{ROOT}">Kembali ke beranda</a></div></section>', ROOT)
(D / "gaya.css").write_text(CSS, encoding="utf-8", newline="\n")
(D / ".nojekyll").touch()
