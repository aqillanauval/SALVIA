using System;using System.Collections.Generic;using System.Linq;
namespace RWB{
/// Satu mini-game ACCESS LAB: siapa tuan rumahnya, apa yang dipelajari, dan pengetahuan yang dibawa ke misi. Lulus satu mini-game = satu bintang.
public class DataMini{
 public string id,judul,tokoh,tujuan,menit;public string[] info;/** Yang tidak diajarkan di sini, supaya pemain tahu batas bekalnya. */public string batas;/** Misi yang paling terbantu; ditawarkan tepat sebelum misi itu. */public int sebelum;public Type pengendali;
 /// Rata-rata tiga ukuran yang dibutuhkan untuk mendapat bintang.
 public const int Target=70;
 public static readonly DataMini[] Semua={
  // ---- Luna
  new(){id="braille",batas="Kamu sudah mengenal pola dan letak labelnya. Membaca Braille dengan ujung jari membutuhkan latihan panjang bersama pembaca Braille.",sebelum=2,judul="Braille Builder",tokoh="luna",menit="6-8 menit",pengendali=typeof(BrailleBuilder),tujuan="Susun huruf dan nomor ruangan dalam Braille, lalu pasang labelnya di tempat yang dicari jari.",
   info=new[]{"Label Braille paling berguna di kedua ujung pegangan tangga karena tangan memang sudah ada di sana.","Tidak semua orang netra membaca Braille, jadi sediakan juga suara dan penanda lantai."}},
  new(){id="kompas",batas="Permainan ini tidak meniru cara Luna mendengar. Kemampuannya bernavigasi dilatih bertahun-tahun.",sebelum=2,judul="Sound Compass",tokoh="luna",menit="4-6 menit",pengendali=typeof(SoundCompass),tujuan="Cari arah bunyi dengan dua telinga, menoleh saat ragu, lalu beri petunjuk jalan yang bisa dipakai.",
   info=new[]{"Petunjuk arah yang baik menyebut arah dan jarak, misalnya \"pintu di arah jam satu, sepuluh langkah\".","Bunyi dari depan dan belakang mudah tertukar. Menoleh sedikit membuat arahnya jelas."}},
  new(){id="navigasi",batas="Sebagian angkanya memakai standar Amerika Serikat. Petunjuk di gedung sungguhan tetap harus dicoba oleh orang netra yang memakainya.",sebelum=2,judul="Accessible Wayfinding",tokoh="luna",menit="6-8 menit",pengendali=typeof(Wayfinding),tujuan="Pasang petunjuk di maket gedung dan temukan benda yang lolos dari sapuan tongkat.",
   info=new[]{"Ubin garis berarti jalan terus, sedangkan ubin titik berarti berhenti dan periksa keadaan.","Benda yang menonjol lebih dari 10 cm di atas 68,5 cm lolos dari tongkat dan bisa terbentur."}},
  // ---- Mika
  new(){id="isyarat",batas="Kamu sudah mengenal cara kerja BISINDO, tetapi belum belajar berbahasa isyarat. Pelajari gerakannya dari penutur Tuli.",sebelum=1,judul="Sign It!",tokoh="mika",menit="6-8 menit",pengendali=typeof(SignIt),tujuan="Kenali cara kerja BISINDO: lima unsur isyarat, penanda di wajah, dan susunan kalimatnya.",
   info=new[]{"Dapatkan perhatiannya dulu lewat tepukan di bahu atau perubahan cahaya, lalu pastikan wajahmu terlihat.","Alis dan gerak kepala Mika bisa mengubah pernyataan menjadi pertanyaan atau sangkalan, jadi lihat wajahnya juga."}},
  new(){id="pesan",batas="Pesan tertulis tidak cocok untuk semua orang Tuli karena sebagian lebih nyaman memakai bahasa isyarat.",sebelum=1,judul="Message Without Sound",tokoh="mika",menit="5-7 menit",pengendali=typeof(SilentMessage),tujuan="Tulis pesan darurat dengan lima isi yang membuat orang langsung bergerak.",
   info=new[]{"Pesan darurat yang lengkap berisi bahaya, lokasi, tindakan, waktu, dan pengirimnya.","Kalau ada juru bahasa isyarat, tetap lihat dan ajak bicara orang Tulinya."}},
  new(){id="tanda",batas="Kamu mempelajari alasan di balik aturannya. Alarm sungguhan tetap dirancang dan diperiksa ahli proteksi kebakaran.",sebelum=3,judul="Visual Alert Designer",tokoh="mika",menit="5-7 menit",pengendali=typeof(VisualAlert),tujuan="Hitung kedip lampu yang aman dan rancang tanda bahaya yang tetap terbaca saat listrik padam.",
   info=new[]{"Lampu tanda berkedip satu sampai dua kali per detik dan harus serempak. Lebih dari tiga kali sudah berisiko.","Pasang tanda visual juga di tempat orang bisa sendirian, seperti toilet dan kamar asrama."}},
  // ---- Alex
  new(){id="ramp",batas="Perhitungan ini membantumu mengenali ramp yang keliru. Pembangunannya tetap harus diperiksa ahli bangunan.",sebelum=3,judul="Ramp Engineer",tokoh="alex",menit="6-8 menit",pengendali=typeof(RampEngineer),tujuan="Hitung panjang ramp, bordes, dan pegangannya, lalu biarkan Alex mengujinya.",
   info=new[]{"Ramp luar ruang paling curam 1:12, jadi undakan 14 cm membutuhkan ramp sepanjang 168 cm.","Lebar bersihnya minimal 95 cm, di ujungnya perlu tempat datar 120 cm, dan setiap 9 meter perlu bordes."}},
  new(){id="rute",batas="Angka ini batas Alex dengan kursi rodanya. Pemakai lain bisa punya batas yang berbeda, jadi tanyakan dulu.",sebelum=3,judul="Wheel Route Challenge",tokoh="alex",menit="6-8 menit",pengendali=typeof(WheelRoute),tujuan="Ukur ambang, lorong, dan kemiringan jalan, lalu antar Alex sampai ke Balai.",
   info=new[]{"Jalur terpendek di peta belum tentu bisa dilalui. Periksa undakan, lebar, dan permukaannya.","Kursi roda butuh sekitar 152 cm untuk berputar penuh, dan ambang di atas 13 mm sudah perlu ramp."}},
  new(){id="tanya",batas="Kamu sudah tahu urutan yang aman, tetapi belum terlatih mendorong. Berlatihlah bersama orang yang sudah terbiasa.",sebelum=1,judul="Ask Before Helping",tokoh="alex",menit="5-7 menit",pengendali=typeof(AskFirst),tujuan="Latihan menawarkan bantuan, menunggu, dan mendorong kursi roda dengan aman.",
   info=new[]{"Tanyakan dulu, tunggu jawabannya, lalu ikuti cara yang ia minta.","Turunkan kursi roda dari trotoar dengan mundur, roda belakang lebih dulu, dan kunci kedua rem saat berhenti."}},
  // ---- Raka
  new(){id="langkah",batas="Cara ini cocok untuk Raka. Orang autistik lain bisa membutuhkan cara yang berbeda.",sebelum=2,judul="Step by Step",tokoh="raka",menit="5-7 menit",pengendali=typeof(StepByStep),tujuan="Pecah petunjuk yang ruwet sesuai batas ingatan orang, lalu beri waktu untuk mencernanya.",
   info=new[]{"Beri satu petunjuk pendek setiap kali, lengkap dengan tempat dan tindakannya.","Kepala orang menampung sekitar empat langkah. Setelah bertanya, tunggu dan jangan diulang terlalu cepat."}},
  new(){id="cocok",batas="Raka dan Dimas tidak mewakili semua orang. Tanyakan selalu cara berkomunikasi yang dipilih lawan bicaramu.",sebelum=2,judul="Communication Match",tokoh="raka",menit="6-8 menit",pengendali=typeof(CommMatch),tujuan="Cocokkan bentuk pesan dengan orangnya dan pahami orang yang berbicara lewat papan gambar.",
   info=new[]{"Kabar yang sama bisa disampaikan dalam bentuk berbeda. Tanyakan bentuk mana yang paling enak.","Orang yang memakai papan gambar tetap menyusun kalimatnya sendiri. Tunggu dan jangan menebak."}},
  new(){id="tenang",batas="Sudut ini ditata untuk Raka dan Dimas. Ruang tenang untuk orang lain harus ditata bersama orangnya.",sebelum=4,judul="Quiet Space Designer",tokoh="raka",menit="6-8 menit",pengendali=typeof(QuietSpace),tujuan="Tata sudut tenang untuk dua orang dan hitung batas waktu di dekat suara keras.",
   info=new[]{"Sudut tenang yang baik bisa diatur pemakainya: lampunya, suaranya, dan sekatnya.","Bising 85 desibel aman paling lama 8 jam. Setiap naik 3 desibel, waktunya tinggal separuh."}},
  // ---- Bu Sari
  new(){id="jalan",batas="Kebutuhan Bu Sari tidak mewakili semua lansia. Lorong sungguhan perlu dicoba oleh beberapa pemakainya.",sebelum=4,judul="Safe Walkway",tokoh="sari",menit="4-6 menit",pengendali=typeof(SafeWalkway),tujuan="Ukur hambatan di lorong, pilih perbaikannya, dan lihat apakah Bu Sari bisa lewat.",
   info=new[]{"Jalur yang rata pun tetap membutuhkan tempat duduk bersandaran.","Pegangan harus menerus di dua ketinggian, 65 dan 80 cm, dan benda di dinding menonjol paling banyak 10 cm."}},
  new(){id="singgah",batas="Jarak 100 meter adalah batas Bu Sari. Orang lain bisa membutuhkan bangku yang lebih rapat.",sebelum=4,judul="Rest Point Planner",tokoh="sari",menit="6-8 menit",pengendali=typeof(RestPoint),tujuan="Pesan bangku yang benar dan hitung letaknya supaya Bu Sari sampai tanpa kelelahan.",
   info=new[]{"Hitung jarak antarbangku. Bu Sari perlu duduk paling jauh setiap 100 meter.","Bangku setinggi 47 cm dengan sandaran tangan lebih mudah ditinggalkan daripada bangku yang rendah."}}};
 public static DataMini Cari(string id)=>Semua.First(d=>d.id==id);public static DataMini[] Milik(string tokoh)=>Semua.Where(d=>d.tokoh==tokoh).ToArray();
}
/// Lencana tiap tuan rumah, didapat setelah mini-game syaratnya berbintang.
public class DataLencana{
 public string tokoh,nama;public string[] syarat;
 public static readonly DataLencana[] Semua={
  new(){tokoh="luna",nama="Braille Explorer",syarat=new[]{"braille"}},new(){tokoh="mika",nama="Visual Communicator",syarat=new[]{"isyarat"}},new(){tokoh="alex",nama="Access Architect",syarat=new[]{"ramp"}},
  new(){tokoh="raka",nama="Sensory Ally",syarat=new[]{"tenang"}},new(){tokoh="sari",nama="Safe Path Guardian",syarat=new[]{"jalan","singgah"}}};
 public static DataLencana Cari(string tokoh)=>Semua.First(l=>l.tokoh==tokoh);/** Judul mini-game yang jadi syaratnya, siap dibaca. */public string Syarat=>string.Join(" dan ",syarat.Select(i=>DataMini.Cari(i).judul));
}}
