using System.Collections.Generic;
namespace RWB{
/// Satu catatan pengetahuan beserta sumbernya. Muncul di dalam mini-game, di halaman hasil, dan di Buku Saku.
public class Materi{
 public string judul,isi,sumber,tautan;public Materi(string j,string i,string s,string t){judul=j;isi=i;sumber=s;tautan=t;}
 const string ADA3="https://www.access-board.gov/ada/chapter/ch03/",ADA7="https://www.access-board.gov/ada/chapter/ch07/",PUPR="https://spi.unej.ac.id/wp-content/uploads/2021/10/Lamp2-PermenPUPR14-2017.pdf",FAQ="https://www.pusbisindo.org/faq",JKT="https://dcktrp.jakarta.go.id/website-admin/storage/ppid/informasi_publik/Buku%20Saku%20Disabilitas%20Edisi%202%20-%20Ebook.pdf",
  RODA="https://redcross.org.uk/get-help/hire-a-wheelchair/using-your-wheelchair",NHS="https://www.berkshirehealthcare.nhs.uk/media/109515188/bh610-v11-jan23-using-wheelchairs-assisting-wchair-users-digital.pdf",BANGKU="https://www.marshalls.co.uk/landscaping/blog/street-furniture-design-and-the-equalities-act",NAS="https://www.autism.org.uk/advice-and-guidance/topics/communication/tips",LELAH="https://www.autism.org.uk/advice-and-guidance/topics/behaviour/meltdowns/all-audiences",STROBO="https://drum.lib.umd.edu/handle/1903/6802",AAC="https://www.colorado.edu/outreach/aac/Module2/communicationpartnertips";
 /// Glosarium video BISINDO kebencanaan yang diperagakan penutur Tuli. Hanya ditautkan karena izin memakai ulang videonya belum diminta.
 public const string Glosarium="https://www.pusbisindo.org/kosa-isyarat/glosarium-digital/kosa-isyarat-kebencanaan-dan-penanggulangan-bencana";
 static Materi M(string j,string i,string s,string t)=>new(j,i,s,t);
 public static readonly Dictionary<string,Materi[]> Semua=new(){
  ["braille"]=new[]{
   M("Enam titik dalam satu sel","Titik 1, 2, 3 ada di kolom kiri dan titik 4, 5, 6 di kolom kanan. Huruf A sampai J hanya memakai empat titik teratas. K sampai T memakai pola yang sama ditambah titik 3.","Jurnal JDKV Unesa","https://ejournal.unesa.ac.id/index.php/JDKV/article/download/67846/50248/165654"),
   M("Angka meminjam huruf","Tanda angka berupa titik 3-4-5-6 ditaruh di depan. Setelah itu A sampai I dibaca 1 sampai 9 dan J dibaca 0. Lantai 2 berarti tanda angka diikuti pola huruf B.","Jurnal JDKV Unesa","https://ejournal.unesa.ac.id/index.php/JDKV/article/download/67846/50248/165654"),
   M("Titiknya harus pas di ujung jari","Pada papan tanda, tinggi titik Braille 0,6 sampai 0,9 mm dan jarak antartitiknya 2,3 sampai 2,5 mm. Kalau diperbesar seperti huruf cetak, satu sel tidak lagi muat di ujung jari.","ADA 703.3, standar Amerika Serikat",ADA7),
   M("Label pintu dipasang di sisi gagang","Label dipasang 122 sampai 152 cm dari lantai di samping gagang pintu, bukan di daun pintunya. Dengan begitu orang yang sedang membaca tidak terbentur saat pintu dibuka.","ADA 703.4, standar Amerika Serikat",ADA7)},
  ["kompas"]=new[]{
   M("Dua telinga membandingkan waktu","Bunyi dari kanan tiba di telinga kanan lebih dulu, paling jauh sekitar 0,7 milidetik lebih awal. Dari selisih sekecil itu otak menebak arahnya.","Ringkasan penelitian pendengaran dua telinga","https://en.wikipedia.org/wiki/Interaural_time_difference"),
   M("Depan dan belakang mudah tertukar","Bunyi dari depan dan dari belakang tiba di kedua telinga hampir bersamaan. Menoleh sedikit membuat selisihnya berubah sehingga arahnya jadi jelas.","Ringkasan penelitian lokalisasi bunyi","https://en.wikipedia.org/wiki/Sound_localization"),
   M("Arah dihitung dari badannya","Sebutkan kiri atau kanan, jaraknya, atau arah jam. Jam 12 berarti lurus di depan orangnya dan jam 3 berarti di kanannya. Kata \"di sana\" hanya berguna bagi yang melihat tanganmu.","Guide Dogs NSW/ACT, Australia","https://nsw.guidedogs.com.au/learn-accessibility/welcoming-someone-who-has-low-vision-or-blindness")},
  ["navigasi"]=new[]{
   M("Dua pola ubin, dua arti","Ubin bergaris memandu arah berjalan. Ubin bertitik memberi peringatan sebelum tangga, pintu, persimpangan, atau tepi yang berbahaya.","Permen PUPR 14/2017",PUPR),
   M("Label di samping gagang pintu","Tanda raba dipasang 122 sampai 152 cm dari lantai di samping gagang pintu supaya tangan selalu mencarinya di tempat yang sama.","ADA 703.4, standar Amerika Serikat",ADA7),
   M("Kepala juga perlu jalan","Ruang bebas di atas jalur minimal 203 cm. Papan nama gantung dan kolong tangga yang lebih rendah tidak akan ditemukan tongkat sampai kepala terbentur.","ADA 307.4, standar Amerika Serikat",ADA3),
   M("Tongkat tidak menemukan semua benda","Tepi bawah benda di atas 68,5 cm lolos dari sapuan tongkat. Karena itu benda yang menempel di dinding pada tinggi 68,5 sampai 203 cm sebaiknya menonjol paling banyak 10 cm.","ADA 307, standar Amerika Serikat",ADA3)},
  ["isyarat"]=new[]{
   M("BISINDO dan SIBI","BISINDO adalah bahasa alami yang tumbuh di komunitas Tuli. SIBI disusun untuk pengajaran di sekolah dan mengikuti susunan bahasa Indonesia, lengkap dengan imbuhannya. Keduanya bukan bahasa yang sama.","FAQ Pusbisindo",FAQ),
   M("Tuli dan tunarungu","Tuli dengan huruf T besar menyebut identitas sebagai pengguna bahasa isyarat dengan budayanya sendiri. Tunarungu adalah istilah medis. Banyak orang lebih suka disebut Tuli, dan yang paling aman adalah bertanya.","FAQ Pusbisindo",FAQ),
   M("Lima unsur dalam satu isyarat","Satu isyarat tersusun dari bentuk tangan, arah telapak, lokasi, gerakan, dan penanda nonmanual seperti raut wajah dan gerak kepala. Satu unsur saja berubah, artinya bisa ikut berubah.","SgSL Sign Bank, NTU Singapura","https://blogs.ntu.edu.sg/sgslsignbank/language-parameters"),
   M("Wajah ikut membentuk kalimat","Penelitian di Universitas Indonesia mencatat alis dan kepala yang maju sebagai penanda pertanyaan ya atau tidak. Ini kecenderungan, jadi setiap penutur dan daerah bisa berbeda.","Skripsi UI tentang pertanyaan kutub BISINDO","https://lib.ui.ac.id/detail?id=9999920540032&lokasi=lokal"),
   M("Topik di depan, kata tanya di akhir","Kalimat tanya BISINDO cenderung diawali topiknya dan diakhiri kata tanyanya. Susunannya bukan terjemahan kata per kata dari bahasa Indonesia.","Skripsi UI 2017 tentang kalimat nondeklaratif BISINDO","https://lib.ui.ac.id/detail?id=20480032&lokasi=lokal"),
   M("Menggeleng untuk menyangkal","Dalam satu penelitian, gelengan muncul di sekitar seperempat kalimat sangkalan. Selebihnya sangkalan disampaikan lewat isyarat tangan.","N. Palfreyman, disertasi tentang ragam BISINDO","https://clok.uclan.ac.uk/12132/2/Palfreyman%20Nicholas%20Final%20e-Thesis%20%28Master%20Copy%29.pdf"),
   M("Bibir hanya menyimpan sebagian","Dalam bahasa Inggris hanya sekitar 30 sampai 40 persen bunyi yang terlihat di bibir. Sisanya ditebak dari konteks, jadi tulisan atau isyarat jauh lebih aman untuk pesan penting.","UCSF EARS","https://ears.ucsf.edu/node/1491"),
   M("Belajar gerakannya dari penutur Tuli","Glosarium Digital Pusbisindo memuat sekitar 100 istilah kebencanaan dalam video penutur Tuli, antara lain gempa bumi, evakuasi, jalur evakuasi, dan titik kumpul.","Glosarium Digital Pusbisindo",Glosarium),
   M("Nama isyarat diberikan, bukan dipilih","Nama isyarat biasanya diberikan komunitas Tuli dari ciri yang mereka lihat pada orangnya. Sebelum punya, orang memperkenalkan diri dengan mengeja namanya memakai abjad jari.","Silabus kelas BISINDO Linguo","https://linguo.id/silabus/bisindo")},
  ["pesan"]=new[]{
   M("Lima isi pesan peringatan","Orang lebih cepat bertindak kalau pesannya memuat lima hal: bahayanya, lokasinya, apa yang harus dilakukan, kapan, dan siapa yang mengirim.","Mileti dan Sorensen 1990, Oak Ridge National Laboratory","https://www.osti.gov/biblio/6137387"),
   M("Tatap orangnya, bukan juru bahasanya","Juru bahasa isyarat menyampaikan percakapan, sedangkan lawan bicaramu tetap orang Tulinya. Tatap dan sapa dia langsung.","Indonesiabaik.id, etika berinteraksi dengan teman Tuli","https://indonesiabaik.id/infografis/etika-saat-berinteraksi-dengan-kaum-tuli"),
   M("Ganti katanya, jangan diulang","Kalau pesanmu belum dipahami, pakai kata lain yang lebih sederhana. Mengulang kalimat yang sama jarang membantu.","Indonesiabaik.id, etika berinteraksi dengan teman Tuli","https://indonesiabaik.id/infografis/etika-saat-berinteraksi-dengan-kaum-tuli")},
  ["tanda"]=new[]{
   M("Satu sampai dua kedip per detik","Lampu alarm dirancang berkedip satu sampai dua kali per detik. Layar pun tidak boleh berkilat lebih dari tiga kali per detik.","NFPA 72 dan WCAG 2.3.1","https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html"),
   M("Kedip cepat bisa memicu kejang","Sekitar 3 dari 100 orang dengan epilepsi peka cahaya. Kedip 3 sampai 30 kali per detik lazim jadi pemicunya, terutama 16 sampai 25 kali per detik.","Epilepsy Society","https://www.epilepsysociety.org.uk/photosensitive-epilepsy"),
   M("Beberapa lampu harus serempak","Dua lampu yang berkedip bergantian terlihat seperti satu lampu yang berkedip dua kali lebih cepat. Lampu yang terlihat bersamaan harus menyala serempak.","NFPA 72 dan WCAG 2.3.1","https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html"),
   M("Orang tidur butuh getaran","Dalam satu penelitian, lampu kilat membangunkan 57 persen peserta Tuli yang sedang tidur, sedangkan alat getar yang bergetar putus-putus membangunkan semuanya.","E. Du Bois, University of Maryland 2007",STROBO)},
  ["ramp"]=new[]{
   M("Satu banding dua belas","Setiap naik 1 cm butuh ramp paling pendek 12 cm di luar bangunan. Di dalam bangunan boleh 1:10. Undakan 14 cm di luar berarti ramp sepanjang 168 cm.","Permen PUPR 14/2017",PUPR),
   M("Bordes setiap 9 meter","Ramp yang panjang perlu tempat datar untuk beristirahat paling jauh setiap 900 cm. Tangan yang mengayuh terus tanpa jeda akan cepat kehabisan tenaga.","Permen PUPR 14/2017",PUPR),
   M("Dua lapis pegangan","Pegangan dipasang di kedua sisi dengan dua ketinggian, 65 cm dan 80 cm, supaya terjangkau orang yang duduk maupun berdiri.","Permen PUPR 14/2017",PUPR),
   M("Tepi pengaman 10 cm","Tepi setinggi minimal 10 cm di kedua sisi menahan roda depan supaya tidak keluar dari jalur.","Buku Saku Disabilitas DCKTRP Jakarta",JKT)},
  ["rute"]=new[]{
   M("Ruang untuk berputar","Kursi roda butuh lingkaran sekitar 152 cm untuk berputar penuh. Lorong buntu yang lebih sempit memaksa pemakainya mundur sampai keluar.","ADA 304, standar Amerika Serikat",ADA3),
   M("Enam milimeter pun terasa","Beda tinggi sampai 6 mm masih bisa dilalui. Antara 6 dan 13 mm tepinya harus dimiringkan, dan di atas 13 mm sudah perlu ramp.","ADA 303, standar Amerika Serikat",ADA3),
   M("Jalan miring menarik ke samping","Kemiringan ke samping paling besar 2 persen. Lebih dari itu kursi roda terus terseret ke sisi yang rendah dan satu tangan harus menahannya sepanjang jalan.","ADA 403, standar Amerika Serikat","https://www.access-board.gov/ada/chapter/ch04/")},
  ["tanya"]=new[]{
   M("Turun kanstin dengan mundur","Saat menuruni kanstin, balikkan kursi lalu turunkan roda belakang lebih dulu perlahan-lahan. Kalau menghadap depan, orangnya bisa terjungkal ke luar.","NHS Berkshire Healthcare",NHS),
   M("Naik kanstin lewat tuas pengungkit","Saat naik, hadapkan kursi ke depan lalu injak tuas pengungkit di belakang supaya roda depannya terangkat. Tetapi cari dulu jalan yang tidak perlu mengangkat.","NHS Berkshire Healthcare",NHS),
   M("Rem setiap kali berhenti","Kunci kedua rem setiap kali berhenti dan sebelum orangnya berpindah duduk. Pijakan kaki tidak boleh diinjak untuk berdiri.","Palang Merah Inggris",RODA)},
  ["langkah"]=new[]{
   M("Sekitar empat hal sekaligus","Ingatan kerja orang dewasa menampung kira-kira empat potong informasi. Petunjuk berisi tujuh langkah sekaligus pasti ada yang jatuh, siapa pun pendengarnya.","Cowan 2001, Behavioral and Brain Sciences","https://doi.org/10.1017/S0140525X01003922"),
   M("Beri waktu untuk mencerna","Setelah bertanya atau memberi petunjuk, berhentilah dan tunggu. Bertanya lagi terlalu cepat membuat orang harus mulai mencerna dari awal.","National Autistic Society",NAS),
   M("Katakan persis maksudmu","Kiasan, sindiran, dan kata seperti \"nanti\" atau \"sebentar\" bisa diartikan apa adanya. Sebutkan tempat, tindakan, dan waktunya.","National Autistic Society",NAS)},
  ["cocok"]=new[]{
   M("AAC, cara lain untuk berbicara","Papan gambar, kartu kata, dan aplikasi yang bersuara termasuk AAC atau komunikasi augmentatif dan alternatif. Orang yang memakainya memahami pembicaraan, hanya caranya menjawab yang berbeda.","ASHA","https://www.asha.org/practice/communication-access/communication-aids/"),
   M("Tunggu lebih lama dari biasanya","Menyusun kalimat dengan papan gambar perlu waktu. Jangan menebak atau menyelesaikan kalimatnya kecuali diminta.","University of Colorado, tips untuk lawan bicara",AAC),
   M("Siapkan cadangan tanpa baterai","Aplikasi bisa mati bersama ponselnya. Papan gambar berlaminasi tetap bisa dipakai saat listrik padam atau hujan.","University of Colorado, tips untuk lawan bicara",AAC)},
  ["tenang"]=new[]{
   M("Saat seseorang kewalahan","Beri ia waktu dan ruang, tanyakan dengan tenang apakah ia baik-baik saja, lalu minta orang lain tidak menonton. Matikan musik keras dan redupkan lampunya.","National Autistic Society",LELAH),
   M("Bukan tantrum","Kewalahan karena terlalu banyak rangsangan bukan kenakalan dan tidak bisa dihentikan dengan teguran. Yang membantu adalah mengurangi rangsangannya.","National Autistic Society",LELAH),
   M("Batas bising 85 desibel","Bising 85 desibel selama delapan jam sudah berisiko merusak pendengaran. Kira-kira di titik itu orang harus mengeraskan suara untuk berbicara dari jarak satu lengan.","NIOSH, Amerika Serikat","https://www.cdc.gov/niosh/noise/about/noise.html"),
   M("Naik 3 desibel, waktunya tinggal separuh","Setiap bising naik 3 desibel, batas waktunya tinggal separuh. Pada 88 desibel batasnya 4 jam, pada 91 desibel 2 jam, dan begitu seterusnya.","NIOSH, Amerika Serikat","https://www.cdc.gov/niosh/noise/prevent/understand.html")},
  ["jalan"]=new[]{
   M("Batas 6 dan 13 milimeter","Beda tinggi sampai 6 mm boleh dibiarkan tegak. Antara 6 dan 13 mm tepinya dimiringkan, dan di atas 13 mm perlu ramp.","ADA 303, standar Amerika Serikat",ADA3),
   M("Benda di dinding paling banyak menonjol 10 cm","Kotak hidran atau papan pada tinggi 68,5 sampai 203 cm sebaiknya menonjol paling banyak 10 cm. Tongkat menyapu di bawahnya dan tidak akan menemukannya.","ADA 307, standar Amerika Serikat",ADA3),
   M("Pegangan yang menerus","Pegangan dipasang di dua ketinggian, 65 cm dan 80 cm, dan tidak terputus di tengah jalan.","Permen PUPR 14/2017",PUPR)},
  ["singgah"]=new[]{
   M("Tempat duduk setiap 50 meter","Pedoman Inggris menyarankan tempat duduk paling jauh setiap 50 meter di jalur pejalan kaki.","Inclusive Mobility, Inggris","https://www.dorsetcouncil.gov.uk/documents/d/guest/dept-of-transport-inclusive-mobility"),
   M("Berapa jauh orang sanggup berjalan","Sekitar 30 persen penyandang disabilitas yang bisa berjalan tidak sanggup lebih dari 50 meter tanpa berhenti. Dua puluh persen lagi hanya sanggup 50 sampai 200 meter.","Inclusive Mobility, Inggris","https://www.dorsetcouncil.gov.uk/documents/d/guest/dept-of-transport-inclusive-mobility"),
   M("Bangku yang mudah ditinggalkan","Dudukan setinggi 47 sampai 48 cm dengan sandaran tangan sekitar 20 cm di atasnya memudahkan orang berdiri lagi. Bangku yang terlalu rendah justru menjebak.","Marshalls, desain bangku inklusif",BANGKU)}};
}}
