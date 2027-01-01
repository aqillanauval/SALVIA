/** Semua teks dan data situs. Kalimat tokoh diambil dari naskah permainan (Assets/_RWB/Resources/naskah). */
export const RILIS = {
  versi: '1.4.0', ukuran: '184 MB', repo: 'https://github.com/aqillanauval/SALVIA',
  // ZIP diunggah ke GitHub Releases dengan nama persis SALVIA-Windows.zip; "latest" selalu menunjuk rilis terbaru
  unduh: 'https://github.com/aqillanauval/SALVIA/releases/latest/download/SALVIA-Windows.zip',
};

/** Perhentian di jalur. id = id bagian di halaman. */
export const JALUR = [
  ['awal', 'Mulai'], ['cerita', 'Lima babak'], ['peringatan', 'Uji sirene'], ['trotoar', 'Bersihkan trotoar'], ['kampus', 'Jelajahi kampus'], ['lab', 'ACCESS LAB'], ['tokoh', 'Tokoh'], ['akses', 'Akses dan batas'], ['unduh', 'Titik kumpul'],
];

export const INTI = 'Hambatan dalam keadaan darurat tidak selalu berasal dari kondisi seseorang, tetapi juga dapat muncul dari lingkungan yang belum dirancang untuk mengakomodasi kebutuhan setiap orang.';

export const BABAK = [
  { judul: 'Hari Pertama', isi: 'Vicent mendaftar sebagai Academic Buddy di Rumah Layanan. Ia mengira tugasnya menolong orang, padahal ia akan belajar sama banyaknya.', tugas: 'Tandai apa saja yang bisa membuat orang terjebak di koridor kampus.', kata: ['naya', 'Academic Buddy itu teman belajar dan bukan penyelamat.'] },
  { judul: 'Alarm yang Tak Terdengar', isi: 'Sirene baru terdengar sampai ke jalan raya, tetapi tiga dari enam orang yang ikut uji coba tidak bereaksi sama sekali.', tugas: 'Temui mereka satu per satu lalu pasang peringatan yang benar-benar sampai.', kata: ['rendra', 'Pesan kita cuma punya satu bentuk, sedangkan cara orang menerimanya bermacam-macam.'] },
  { judul: 'Lift Berhenti', isi: 'Gempa datang saat tim sedang menguji PetaAkses di Gedung F. Listrik padam dan lift tidak bisa dipakai.', tugas: 'Dengarkan alasan setiap orang lalu sepakati cara keluarnya bersama-sama.', kata: ['naya', 'Setelah semuanya bicara, baru kita putuskan bersama di papan rencana.'] },
  { judul: 'Hari Perbaikan', isi: 'Kampus punya tiga poin untuk lima perbaikan. Ada ramp, selokan, parkir motor, portal, dan lampu darurat yang semuanya menunggu.', tugas: 'Pilih yang didahulukan. Pilihanmu ikut terbawa ke hari banjir.', kata: ['darto', 'Kalau saya memilih selokan di sebelah trotoar itu, Mas.'] },
  { judul: 'Semua Sampai di Samantha Krida', isi: 'Hujan ekstrem membuat air meluap dan listrik seluruh kampus padam. Empat orang belum sampai di tempat berlindung.', tugas: 'Buka petanya, tanya orangnya, lalu pilih jalan sebelum air menutupnya.', kata: ['vicent', 'Semua yang kita pelajari selama ini adalah untuk hari ini.'] },
];

export const NAMA = { vicent: 'Vicent', alex: 'Alex', mika: 'Mika', luna: 'Luna', raka: 'Raka', sari: 'Bu Sari', naya: 'Bu Naya', rendra: 'Pak Rendra', bima: 'Bima', sekar: 'Sekar', reno: 'Reno', darto: 'Pak Darto' };

/** Uji sirene. Isinya ringkasan aturan permainan (Kode/Aturan/Peringatan.cs): siapa menerima kanal yang mana dan sebabnya. */
export const KANAL = [
  { id: 'sirene', nama: 'Sirene', listrik: true }, { id: 'lampu', nama: 'Lampu tanda', listrik: true }, { id: 'pesan', nama: 'Pesan ke ponsel' }, { id: 'relawan', nama: 'Relawan mendatangi' },
];
export const PENERIMA = [
  { id: 'mika', sampai: ['lampu', 'pesan', 'relawan'], sebab: 'Mika Tuli, jadi sirene tidak terdengar.' },
  { id: 'raka', sampai: ['lampu', 'pesan', 'relawan'], sebab: 'Raka memakai peredam telinga karena sirenenya terlalu keras.' },
  { id: 'luna', sampai: ['sirene', 'pesan', 'relawan'], sebab: 'Luna netra, jadi lampu tanda tidak terlihat.' },
  { id: 'alex', sampai: ['sirene', 'lampu', 'pesan', 'relawan'], sebab: 'Belum ada kabar yang sampai ke Alex.' },
  { id: 'sari', sampai: ['lampu', 'relawan'], sebab: 'Kantin Bu Sari jauh dari sirene dan beliau tidak memegang ponsel waktu memasak.' },
  { id: 'darto', sampai: ['sirene', 'lampu', 'relawan'], sebab: 'Pak Darto tidak memegang ponsel.' },
];
/** Kanal yang benar-benar sampai ke satu orang. */
export const kabar = (orang, nyala, padam) => KANAL.filter(k => nyala.includes(k.id) && !(padam && k.listrik) && orang.sampai.includes(k.id)).map(k => k.id);

export const HALANGAN = [
  { id: 'motor', nama: 'Motor', tombol: 'Pindahkan motor', beres: 'Motor sudah di tempat parkir', kata: 'Motornya pas di jalur, Nak. Alat jalan Ibu lebarnya 70 cm dan sisanya tidak cukup.' },
  { id: 'dus', nama: 'Tumpukan dus', tombol: 'Pindahkan dus', beres: 'Dus sudah di pinggir', kata: 'Ada dus di sini. Kalau Ibu memutar lewat rumput, alat jalannya bisa tersangkut.' },
  { id: 'bangku', nama: 'Bangku', tombol: 'Taruh bangku', beres: 'Bangku sudah di tengah jalan', kata: 'Jalannya rata, tetapi kaki Ibu perlu istirahat. Di sini belum ada tempat duduk.' },
  { id: 'papan', nama: 'Papan promosi', tombol: 'Singkirkan papan', beres: 'Papan sudah di pinggir', kata: 'Papan ini berdiri di atas ubin pemandu. Luna juga pasti menabraknya.' },
];
export const SAMPAI = 'Enak sekali jalannya, sampai bisa duduk segala. Besok pisang gorengnya Ibu antar masih hangat.';

/** Jalan di maket kampus. Garis (x, z dalam meter) dan dalamnya air tiap tahap hujan (cm) disalin dari game: Kode/Rute.cs dan Kode/Aturan/Medan.cs. */
export const RUTE = {
  FG: { nama: 'Jalan depan FILKOM', air: [0, 0, 5, 30], garis: [-12, -31, -4, -36, 4, -36.4, 12, -34.4, 38, -34.5, 60, -35.8, 76, -36.8, 87, -36.4, 96, -31, 101, -26.5] },
  GR: { nama: 'Tangga pintas', air: [0, 0, 5, 30], garis: [101, -26.5, 105.8, -22, 106.4, -4.5, 125.4, -4.5, 133.9, -4.5, 134.8, 4, 135.2, 20, 135, 40, 133.2, 51] },
  GK: { nama: 'Jalan ke kantin', air: [0, 5, 20, 40], garis: [101, -26.5, 106, -30, 124, -31, 130, -31.6, 134, -34] },
  KR: { nama: 'Trotoar Jalan Samantha Krida', air: [0, 5, 20, 40], mampet: [0, 15, 30, 50], garis: [134, -34, 134, -20, 134.1, -6, 134.8, 4, 135.2, 20, 135, 40, 133.2, 51] },
  FL: { nama: 'Jalur belakang', air: [0, 0, 0, 20], garis: [-12, -31, -34, -24, -43, -14.5, -58, -12.6, -69, -12.4, -79, -11.5, -70, 4, -58, 24, -50, 31, -45.5, 40, -49, 48] },
  LB: { nama: 'Jalur portal motor', air: [0, 0, 0, 20], garis: [-49, 48, -43.5, 46.5, -39.6, 57, -34.4, 74, -29.5, 90, -23.2, 108, -22, 119.5] },
  BR: { nama: 'Jalur Bundaran', air: [0, 0, 5, 25], garis: [-22, 119.5, -3, 119.6, 10, 118.7, 30, 117.4, 70, 114.6, 107, 112.2, 127, 110.6, 128.4, 92, 131, 76, 131.6, 62, 133.2, 51] },
  VK: { nama: 'Jalan Gerbang BNI', air: [0, 8, 25, 50], garis: [114.5, -124, 116.6, -85, 119.6, -46, 122, -35, 130, -31.6, 134, -34] },
  RS: { nama: 'Jalan ke Samantha Krida', air: [0, 0, 5, 20], garis: [133.2, 51, 131.6, 62, 131, 76, 134, 85, 142, 88.6, 158, 88, 170, 87.4] },
};
/** Game menutup jalan begitu airnya lewat 10 cm. tahap 1 sampai 4; selokan yang mampet membuat trotoarnya tergenang lebih cepat. */
export const tertutup = (tahap, selokanBersih) => Object.keys(RUTE).filter(k => (!selokanBersih && RUTE[k].mampet || RUTE[k].air)[tahap - 1] > 10);
export const TAHAP = ['Belum hujan', 'Hujan mulai deras', 'Air meluap', 'Puncak banjir'];

/** Tempat di maket: letak (x, z dalam meter), tinggi papan namanya, arah kamera (derajat), naik (0 mendatar, 1 miring 45 derajat), jarak. */
export const TEMPAT = [
  { id: 'f', nama: 'Gedung F', di: [0, -4], tinggi: 55, arah: -48, naik: .42, jarak: 3.6, isi: 'Babak ketiga terjadi di sini. Gempa datang saat Alex, Luna, dan Raka berada di lantai empat.' },
  { id: 'r', nama: 'Rumah Layanan', di: [145, 54.7], tinggi: 17, arah: -70, naik: .95, jarak: 1.9, isi: 'Vicent mendaftar sebagai Academic Buddy di sini. Timnya juga menyusun rencana di ruang depannya.' },
  { id: 'k', nama: 'Kantin Bu Sari', di: [129.1, -43], tinggi: 9, arah: 172, naik: .62, jarak: 1, isi: 'Letaknya jauh dari sirene. Karena itu Bu Sari tidak tahu ada uji coba saat sedang memasak.' },
  { id: 'l', nama: 'Perpustakaan', di: [-80, 80], tinggi: 24, arah: 58, naik: .5, jarak: 2.9, isi: 'Raka dan Luna sedang di dekat sini waktu sirene diuji. Raka memakai peredam telinganya.' },
  { id: 'b', nama: 'Bundaran UB', di: [5.4, 108.8], tinggi: 34, arah: -28, naik: .7, jarak: 1.9, isi: 'Salah satu dari empat sirene kampus berdiri di sini dan dirawat oleh Pak Darto.' },
  { id: 's', nama: 'Samantha Krida', di: [171, 108], tinggi: 20, arah: -40, naik: .8, jarak: 2.7, isi: 'Ini tempat berlindung saat banjir. Semua orang harus sampai sebelum jalannya tertutup air.' },
];

/** Pandangan ke semua ruas jalan saat hujannya digeser. */
export const SEMUA_JALAN = { di: [64, 30], tinggi: 0, arah: -14, naik: .8, jarak: 8.6 };

/** ACCESS LAB menurut tuan rumahnya. gambar = nama komponen di Lab.jsx. */
export const LAB = [
  { tokoh: 'luna', main: [
    { judul: 'Braille Builder', gambar: 'Braille', isi: 'Tulis namamu dan lihat bentuk Braille-nya. Label Braille paling berguna di kedua ujung pegangan tangga karena tangan memang sudah ada di sana.' },
    { judul: 'Sound Compass', gambar: 'Kompas', isi: 'Petunjuk yang baik menyebut arah dan jarak. Contohnya, pintu di arah jam satu dan sepuluh langkah lagi.' },
    { judul: 'Accessible Wayfinding', gambar: 'Ubin', isi: 'Ubin garis berarti jalan terus. Ubin titik berarti berhenti dan periksa keadaan.' }] },
  { tokoh: 'mika', main: [
    { judul: 'Sign It!', gambar: 'Bahu', isi: 'Tepuk bahunya atau ubah cahaya ruangan untuk mendapat perhatian, lalu pastikan wajahmu terlihat.' },
    { judul: 'Message Without Sound', gambar: 'Pesan', isi: 'Pesan darurat yang lengkap berisi bahaya, lokasi, tindakan, waktu, dan pengirimnya.' },
    { judul: 'Visual Alert Designer', gambar: 'Kedip', isi: 'Lampu tanda berkedip satu sampai dua kali per detik. Lebih dari tiga kali sudah berisiko.' }] },
  { tokoh: 'alex', main: [
    { judul: 'Ramp Engineer', gambar: 'Ramp', isi: 'Ramp di luar ruang paling curam 1:12. Geser tinggi undakannya dan lihat panjang ramp yang dibutuhkan.' },
    { judul: 'Wheel Route Challenge', gambar: 'Putar', isi: 'Kursi roda butuh sekitar 152 cm untuk berputar penuh. Ambang di atas 13 mm sudah perlu ramp.' },
    { judul: 'Ask Before Helping', gambar: 'Tanya', isi: 'Tanyakan dulu, tunggu jawabannya, lalu ikuti cara yang ia minta.' }] },
  { tokoh: 'raka', main: [
    { judul: 'Step by Step', gambar: 'Langkah', isi: 'Beri satu petunjuk pendek setiap kali, lengkap dengan tempat dan tindakannya.' },
    { judul: 'Communication Match', gambar: 'Bentuk', isi: 'Kabar yang sama bisa disampaikan dalam bentuk yang berbeda. Tanyakan bentuk mana yang paling enak.' },
    { judul: 'Quiet Space Designer', gambar: 'Bising', isi: 'Bising 85 desibel aman paling lama 8 jam. Setiap naik 3 desibel, waktunya tinggal separuh.' }] },
  { tokoh: 'sari', main: [
    { judul: 'Safe Walkway', gambar: 'Pegangan', isi: 'Pegangan harus menerus di dua ketinggian, 65 dan 80 cm. Benda di dinding menonjol paling banyak 10 cm.' },
    { judul: 'Rest Point Planner', gambar: 'Bangku', isi: 'Bu Sari perlu duduk paling jauh setiap 100 meter. Bangkunya setinggi 47 cm dan punya sandaran tangan.' }] },
];
/** Ramp luar ruang paling curam 1:12. */
export const panjangRamp = undakan => undakan * 12;
/** Batas aman dari NIOSH: 85 dB selama 8 jam, separuhnya tiap naik 3 dB. */
export const menitAman = db => 480 / 2 ** ((db - 85) / 3);
const TITIK = { a: '1', b: '12', c: '14', d: '145', e: '15', f: '124', g: '1245', h: '125', i: '24', j: '245', k: '13', l: '123', m: '134', n: '1345', o: '135', p: '1234', q: '12345', r: '1235', s: '234', t: '2345', u: '136', v: '1236', w: '2456', x: '1346', y: '13456', z: '1356' };
/** Huruf ke titik Braille 1–6; selain a–z menjadi sel kosong. */
export const braille = teks => [...teks.toLowerCase()].map(h => ({ huruf: h, titik: [...(TITIK[h] ?? '')].map(Number) }));

export const TOKOH = [
  { id: 'vicent', peran: 'Mahasiswa FILKOM pembuat PetaAkses', isi: 'Kamu bermain sebagai Vicent. Ia bisa mengukur undakan dan lebar jalan dengan ponselnya.', kata: 'Berarti tugasku mengukur jalannya dan bukan menebak kemampuan orangnya.' },
  { id: 'alex', peran: 'Mahasiswa Sistem Informasi', isi: 'Alex memakai kursi roda dan lebih suka mengemudi sendiri. Ia tahu persis undakan mana yang membuatnya berhenti.', kata: 'Satu warna hijau tidak bisa mewakili kami semua.' },
  { id: 'luna', peran: 'Netra dan hafal bunyi kampus', isi: 'Luna berjalan dengan tongkat putih dan mendengar layar ponselnya membacakan peta. Ia juga paling usil di tim.', kata: 'Yang paling penting, sekarang ponselku bisa membacakan isinya.' },
  { id: 'mika', peran: 'Tuli dan berbicara lewat tulisan', isi: 'Mika memakai BISINDO dan menulis di ponselnya. Coba berdiri di depannya supaya ia bisa melihatmu.', kata: 'Fotoku langsung terkirim dan sudah dibaca! Baru sekarang rasanya laporanku didengar.' },
  { id: 'raka', peran: 'Autistik dan sangat teliti', isi: 'Raka memakai peredam telinga saat terlalu bising. Ia menemukan langkah yang dilewatkan orang lain.', kata: 'Menghitung orang itulah langkah nomor empat yang hilang di daftarmu.' },
  { id: 'sari', peran: 'Penjual makanan di kantin', isi: 'Bu Sari berjalan dengan alat bantu dan selalu membawa nasi hangat untuk semua orang.', kata: 'Kalau rutenya dekat, Ibu berani sendiri. Kalau jauh, tolong ada yang menemani, ya.' },
  { id: 'naya', peran: 'Petugas Rumah Layanan', isi: 'Bu Naya mengajari Vicent untuk mendengar dulu sebelum memutuskan apa pun.', kata: 'Karena itu kita dengarkan dulu alasan setiap orang.' },
  { id: 'rendra', peran: 'Pemimpin uji sirene kampus', isi: 'Pak Rendra yakin satu sirene sudah cukup, sampai ia melihat sendiri siapa yang tidak mendengarnya.', kata: 'Syukurlah ketahuannya sekarang dan bukan saat kejadian sungguhan.' },
  { id: 'bima', peran: 'Mahasiswa Teknik yang selalu siap', isi: 'Bima memindahkan motor, menyingkirkan dahan, dan selalu ingin menekan tombolnya sendiri.', kata: 'Boleh saya yang menekan tombolnya, Pak? Saya sudah menunggu momen ini dari tadi malam.' },
  { id: 'sekar', peran: 'Sahabat Mika yang bisa berbahasa isyarat', isi: 'Sekar tahu cara menyapa Mika dan sabar menjelaskannya kepada orang baru.', kata: 'Coba jalan ke depannya supaya dia bisa melihatmu.' },
  { id: 'reno', peran: 'Teman Vicent yang suka biskuit gratis', isi: 'Reno memarkir motor di tempat yang salah dan belajar kenapa hal itu jadi masalah.', kata: 'Ya ampun, aku tidak pernah terpikir sampai situ. Maaf, ya.' },
  { id: 'darto', peran: 'Perawat sirene dan portal kampus', isi: 'Pak Darto merawat sirene, selokan, dan portal. Ia tahu alat mana yang ikut mati saat listrik padam.', kata: 'Begitu PLN mati, ya ikut mati.' },
];

export const BATAS = [
  'Materinya belum diperiksa ahli kebencanaan, jadi ikuti petunjuk resmi saat bencana sungguhan terjadi.',
  'Adegan BISINDO belum diperiksa komunitas Tuli, dan naskahnya masih perlu dibaca orang yang mengalaminya sendiri.',
  'Pembaca layar belum didukung penuh, sehingga pemain netra belum bisa bermain mandiri.',
  'Ruang, tangga, dan semua hambatan di dalamnya rekaan. Universitas Brawijaya bukan pengembang dan bukan mitra resmi.',
];

export const PASANG = [
  ['Unduh berkas ZIP', `Ukurannya ${RILIS.ukuran}. Simpan di mana saja, misalnya di folder Downloads.`],
  ['Ekstrak semuanya', 'Klik kanan berkasnya lalu pilih Extract All. Game tidak bisa dibuka langsung dari dalam ZIP.'],
  ['Buka SALVIA.exe', 'Kalau Windows menampilkan layar biru, pilih More info lalu Run anyway.'],
];

export const TOMBOL = [['W A S D', 'Berjalan'], ['Mouse atau panah', 'Melihat sekeliling'], ['Shift', 'Berlari'], ['E', 'Bicara dan memakai benda'], ['F', 'Mengukur'], ['M', 'Peta'], ['Tab', 'Dasbor tim'], ['Q', 'Tas'], ['Esc', 'Jeda']];

export const TANYA = [
  ['Kenapa Windows memberi peringatan?', 'Berkasnya belum ditandatangani secara digital, jadi Windows belum mengenal pembuatnya. Kode sumbernya bisa kamu lihat di GitHub kalau kamu ingin memeriksanya dulu.'],
  ['Apakah bisa dimainkan di Mac atau ponsel?', 'Belum. Versi yang tersedia baru untuk PC Windows.'],
  ['Apakah bisa dimainkan tanpa suara atau tanpa mouse?', 'Bisa. Semua petunjuk suara punya bentuk tulisan, dan seluruh permainan bisa dijalankan dengan papan ketik saja. Gamepad juga didukung.'],
  ['Apakah tempat dan orangnya sungguhan?', 'Letak gedungnya mengikuti peta OpenStreetMap kampus Universitas Brawijaya. Tokoh, ruang dalam, dan hambatannya rekaan.'],
  ['Bolehkah dipakai di kelas atau pelatihan?', 'Silakan pakai sebagai bahan diskusi. Jangan jadikan satu-satunya bahan pelatihan karena isinya belum diperiksa ahli.'],
];
