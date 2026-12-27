using System;using System.Collections.Generic;using System.Linq;
namespace RWB.Aturan{
/// Huruf Braille sebagai enam titik: kolom kiri 1-2-3, kolom kanan 4-5-6 (bit 0–5).
/// Pola alfabet dasar internasional. Perlu diperiksa pembaca Braille sebelum dirilis.
public static class Braille{
 static int T(params int[] t)=>t.Sum(x=>1<<(x-1));
 static readonly int[] AJ={T(1),T(1,2),T(1,4),T(1,4,5),T(1,5),T(1,2,4),T(1,2,4,5),T(1,2,5),T(2,4),T(2,4,5)};
 /// # = tanda angka; sesudahnya 1–9 dan 0 memakai pola A–J.
 /// A–J memakai empat titik atas; K–T = A–J ditambah titik 3; U V X Y Z = A–E ditambah titik 3 dan 6; W pengecualian.
 public static int Titik(char c){c=char.ToUpperInvariant(c);if(c=='W')return T(2,4,5,6);if(c=='#')return T(3,4,5,6);if(c is >='0' and <='9')return AJ[(c-'0'+9)%10];int i=c-'A';if(i is <0 or >25)throw new ArgumentOutOfRangeException(nameof(c));if(i<10)return AJ[i];if(i<20)return AJ[i-10]|T(3);return AJ[c<'W'?i-20:i-21]|T(3,6);}
 public static string Sebut(int t){var L=Enumerable.Range(1,6).Where(i=>(t&1<<(i-1))!=0).ToArray();return L.Length==0?"kosong":string.Join("-",L);}
}
/// Rancangan ramp dan pemeriksaannya. Batas mengikuti Lampiran II Permen PUPR 14/PRT/M/2017 untuk ramp di luar gedung; dipakai sebagai acuan belajar, bukan pengganti perancang bangunan.
public struct Ramp{
 public int tinggi,panjang,lebar,datar;public bool pegangan,kesat,tepi; // sentimeter; datar = area datar di ujung bawah
 public const int Landai=12,LebarMin=95,LebarTepi=120,DatarMin=120;
 /// Tingkat dengan ruang terbatas: tinggi undakan dan jarak dari teras ke halangan (cm). Panjang ramp berubah per 10 cm.
 public static readonly (int tinggi,int ruang)[] Terbatas={(30,490),(35,550),(40,610)};
 public float Banding=>tinggi>0?panjang/(float)tinggi:99;public float Derajat=>(float)(Math.Atan2(tinggi,panjang)*180/Math.PI);
 /// Sebab ramp belum layak, dari yang paling dulu ditemui kursi roda. Kosong = layak. diuji = bagian yang dinilai pada tingkat ini.
 public List<string> Periksa(string diuji){var L=new List<string>();bool U(string k)=>diuji.Contains(k);
  if(U("datar")&&datar<DatarMin)L.Add("datar");if(U("lebar")&&lebar<(tepi?LebarTepi:LebarMin))L.Add("lebar");if(U("tepi")&&!tepi)L.Add("tepi");if(U("kesat")&&!kesat)L.Add("kesat");if(U("curam")&&panjang<tinggi*Landai)L.Add("curam");if(U("pegangan")&&!pegangan)L.Add("pegangan");return L;}
}
/// Suara dari delapan arah, searah jarum jam mulai dari depan. Dipakai sekaligus oleh bunyi dan batang keras-lemah di panel, jadi keduanya selalu menyampaikan hal yang sama.
public static class Telinga{
 static double Sudut(int arah)=>arah*Math.PI/4;
 public static float Kanan(int arah)=>(float)(.6+.4*Math.Sin(Sudut(arah)));public static float Kiri(int arah)=>(float)(.6-.4*Math.Sin(Sudut(arah)));
 /// 1 = jernih (depan), 0 = paling teredam (belakang).
 public static float Jernih(int arah)=>(float)(.5+.5*Math.Cos(Sudut(arah)));public static int Relatif(int tempat,int hadap)=>((tempat-hadap)%8+8)%8;
 /// Petunjuk untuk tebakan yang meleset, tanpa membocorkan jawabannya.
 public static string Petunjuk(int tebak,int benar){int S(int a)=>Math.Sign(Math.Round(Math.Sin(Sudut(a)),3));int M(int a)=>Math.Sign(Math.Round(Math.Cos(Sudut(a)),3));if(S(tebak)!=S(benar))return S(benar)==0?"Kedua telinga menerima suara yang sama kerasnya, jadi sumbernya tidak di samping.":$"Bandingkan kedua telinganya dulu. Suaranya lebih keras di telinga {(S(benar)>0?"kanan":"kiri")}.";return M(benar)==0?"Sisinya sudah tepat. Suaranya tidak sejernih dari depan dan tidak seredam dari belakang.":M(benar)>0?"Sisinya sudah tepat. Suaranya jernih, jadi sumbernya lebih ke depan.":"Sisinya sudah tepat. Suaranya teredam, jadi sumbernya lebih ke belakang.";}
}
/// Alat peringatan yang bisa dilihat: lampu, isi layar, letak, dan sumber listriknya.
public struct AlatTanda{
 public int lampu,letak,pesan,daya; // lampu 0 mati, 1 pelan, 2 terlalu cepat; letak 0 tinggi, 1 terhalang; pesan 0 singkat tanpa arah, 1 jelas, 2 kepanjangan; daya 0 listrik saja, 1 dengan baterai
 public static readonly string[] Keadaan={"biasa","jauh","padam","silau"};
 /// Bagian yang gagal pada satu keadaan, atau null bila alatnya bekerja.
 public string Gagal(string k)=>k switch{"biasa"=>lampu==0?"lampu":pesan==0?"pesan":null,"jauh"=>letak==1?"letak":pesan==2?"pesan":null,"padam"=>daya==0?"daya":null,"silau"=>lampu==2?"lampu":null,_=>throw new ArgumentOutOfRangeException(nameof(k))};
}
/// Kebutuhan seseorang saat menempuh jalan. Angkanya milik tokoh di permainan ini, bukan patokan untuk semua orang.
public class Penempuh{public string id;public int undakan,lebar,air,duduk;public bool rusak;
 public static readonly Penempuh Alex=new(){id="alex",undakan=2,lebar=95,air=5,duduk=9999},Sari=new(){id="sari",undakan=5,lebar=70,air=2,duduk=100};}
/// Peta kecil di meja maket: tempat yang dihubungkan ruas jalan.
public class PetaMaket{
 public class Ruas{public int a,b,meter,undakan,air,lebar=150;public bool rusak,landai;public string ket="rata dan lebar";public int Lawan(int t)=>t==a?b:a;}
 public string[] nama;public bool[] bangku;public Ruas[] ruas;public int dari,ke;
 public IEnumerable<Ruas> Dari(int t)=>ruas.Where(r=>r.a==t||r.b==t);
 /// Sebab sebuah ruas tidak bisa ditempuh, atau null. lelah = meter sejak terakhir duduk.
 public static string Halangan(Ruas r,Penempuh o,int lelah)=>r.undakan>o.undakan?"undakan":r.lebar<o.lebar?"sempit":r.air>o.air?"air":r.rusak&&!o.rusak?"rusak":lelah+r.meter>o.duduk?"jauh":null;
 /// Jarak terpendek yang benar-benar bisa ditempuh; -1 bila tidak ada.
 public int Terbaik(Penempuh o)=>Cari(o,dari,0,0,new());public int TerpendekDiKertas()=>Cari(new(){undakan=999,lebar=0,air=999,duduk=9999,rusak=true},dari,0,0,new());
 /// Ruas berikutnya di jalur terpendek yang bisa ditempuh dari t, atau null.
 public Ruas Arah(Penempuh o,int t,int lelah){Ruas baik=null;int n0=int.MaxValue;if(bangku[t])lelah=0;foreach(var r in Dari(t))if(Halangan(r,o,lelah)==null){int n=Cari(o,r.Lawan(t),r.meter,lelah+r.meter,new(){t});if(n>=0&&n<n0)(n0,baik)=(n,r);}return baik;}
 int Cari(Penempuh o,int t,int jarak,int lelah,HashSet<int> lewat){if(t==ke)return jarak;lewat.Add(t);if(bangku[t])lelah=0;int baik=-1;foreach(var r in Dari(t)){int b=r.Lawan(t);if(lewat.Contains(b)||Halangan(r,o,lelah)!=null)continue;int n=Cari(o,b,jarak+r.meter,lelah+r.meter,lewat);if(n>=0&&(baik<0||n<baik))baik=n;}lewat.Remove(t);return baik;}
 /// Kampus mini, rekaan. hujan = sesudah hujan deras.
 public static PetaMaket Kampus(bool hujan)=>new(){dari=0,ke=7,nama=new[]{"Gedung F","Taman","Kantin","Perpustakaan","Simpang Tugu","Rumah Layanan","Parkiran","Balai"},bangku=new[]{true,true,true,true,false,true,false,true},ruas=new[]{
  new Ruas{a=0,b=1,meter=55},new Ruas{a=1,b=2,meter=70,undakan=14,ket="empat anak tangga, masing-masing 14 cm"},new Ruas{a=1,b=4,meter=55,air=hujan?2:0,ket=hujan?"lebar, airnya tinggal 2 cm":"rata dan lebar"},new Ruas{a=0,b=3,meter=60},new Ruas{a=3,b=4,meter=65},
  new Ruas{a=3,b=6,meter=55,rusak=true,ket="paving pecah dan berlubang"},new Ruas{a=4,b=2,meter=65,air=hujan?12:0,ket=hujan?"tergenang air 12 cm":"rata dan lebar"},new Ruas{a=4,b=5,meter=45,lebar=80,ket="menyempit jadi 80 cm karena pot besar"},new Ruas{a=4,b=6,meter=55},
  new Ruas{a=2,b=5,meter=50,landai=true,ket="ada ramp yang landai"},new Ruas{a=6,b=7,meter=150,ket="rata, tetapi memutar jauh lewat belakang"},new Ruas{a=5,b=7,meter=60}}};
}
/// Menempatkan bangku di sepanjang jalan supaya jarak antartempat duduk tidak melebihi batas.
public static class Singgah{
 public const int Panjang=370,Batas=100,Bangku=3;public class Tempat{public string nama,cerah,hujan;public int meter;public bool baikCerah,baikHujan;}
 public static readonly Tempat[] Semua={
  new(){nama="Depan kantin",meter=60,baikCerah=true,baikHujan=true,cerah="Tanahnya rata dan ada atapnya.",hujan="Tetap kering karena beratap."},
  new(){nama="Samping pos satpam",meter=95,baikCerah=true,baikHujan=true,cerah="Tanahnya rata dan ada atapnya.",hujan="Tetap kering karena beratap."},
  new(){nama="Tikungan jalan",meter=130,cerah="Tanahnya miring sehingga bangku akan oleng.",hujan="Tanahnya masih miring dan sekarang licin."},
  new(){nama="Bawah pohon besar",meter=185,baikCerah=true,cerah="Tanahnya rata dan teduh.",hujan="Tanahnya tergenang dan airnya masih menetes."},
  new(){nama="Teras kelas",meter=190,baikHujan=true,cerah="Beratap, tetapi harus naik dua undakan.",hujan="Beratap, dan tadi pagi sudah dipasangi ramp."},
  new(){nama="Selasar lab",meter=280,baikCerah=true,cerah="Tanahnya rata dan ada atapnya.",hujan="Atapnya bocor dan lantainya basah."},
  new(){nama="Depan koperasi",meter=285,baikHujan=true,cerah="Tempatnya persis di tengah jalur orang lewat.",hujan="Sudah digeser ke tepi jalur dan diberi atap."},
  new(){nama="Dekat gerbang",meter=345,baikCerah=true,cerah="Tanahnya rata, tetapi tidak ada atap.",hujan="Tidak ada atap, jadi bangkunya basah kuyup."}};
 /// Tempat Bu Sari berhenti: meter ke berapa dan sebabnya ("jauh" atau nomor tempat yang buruk). (-1, null) = sampai tujuan.
 public static (int meter,string sebab,int tempat) Uji(IEnumerable<int> pilih,bool hujan){int duduk=0;foreach(int i in pilih.OrderBy(i=>Semua[i].meter)){var t=Semua[i];if(t.meter-duduk>Batas)return(duduk+Batas,"jauh",-1);if(!(hujan?t.baikHujan:t.baikCerah))return(t.meter,"buruk",i);duduk=t.meter;}return Panjang-duduk>Batas?(duduk+Batas,"jauh",-1):(-1,null,-1);}
}
/// Tiga ukuran hasil belajar tiap stasiun, 0–100.
[Serializable]public class NilaiLab{public string id;public int paham,terap,putus;public int Rata=>(int)Math.Round((paham+terap+putus)/3.0);
 public static int Coba(int ke)=>ke switch{<=1=>100,2=>70,3=>50,_=>30};
 public static int Rerata(IEnumerable<int> L){var a=L.ToArray();return a.Length==0?0:(int)Math.Round(a.Average());}}
}
