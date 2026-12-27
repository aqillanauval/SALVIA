using System.Collections.Generic;using System.Linq;
namespace RWB.Aturan{
/// Satu keputusan pemain di mini-game. dulu dan akibat hanya terisi bila pilihan pertamanya keliru; keduanya ditunjukkan lagi di layar hasil.
public class Jejak{public string judul,dulu,akibat,jadi;public int coba=1;public bool Langsung=>coba<=1;}
/// Kata tuan rumah tentang cara pemain menyelesaikan stasiunnya, disusun dari keputusan yang benar-benar diambil.
public static class Kesan{
 static readonly Dictionary<string,(string[] kata,string ingat,string mulus)> K=new(){
  ["luna"]=(new[]{"Kamu tidak menebak apa yang kubutuhkan. Kamu mencari tahu dulu dan itu terasa bedanya.","Sebagian besar petunjukmu sudah bisa kupakai sendiri. Sisanya tinggal dilatih sedikit lagi.","Hari ini kamu berani mencoba banyak hal. Ayo kita ulangi bagian yang masih membingungkan."},"Yang paling kuingat, tadi kamu sempat memilih {0} lalu menggantinya sendiri.","Semua keputusanmu langsung tepat pada percobaan pertama."),
  ["mika"]=(new[]{"Aku merasa diajak bicara, bukan cuma dikabari. Itu jarang sekali terjadi.","Aku bisa mengikuti hampir semuanya. Tinggal beberapa bagian yang masih perlu diperjelas.","Beberapa bagian belum sampai ke aku. Coba sekali lagi, aku tunggu di sini."},"Yang paling kuingat, tadi kamu sempat memilih {0} lalu memperbaikinya.","Semuanya langsung sampai pada percobaan pertama."),
  ["alex"]=(new[]{"Kamu membetulkan jalannya, bukan mengangkat kursiku. Bantuan seperti itu yang paling aku suka.","Sudah jauh lebih enak. Kalau kamu ulangi sekali lagi pasti mulus semua.","Masih ada yang tersangkut hari ini. Kita bongkar lagi bareng-bareng, yuk."},"Yang paling kuingat, tadi kamu sempat memilih {0} lalu menggantinya sendiri.","Hebatnya lagi, semua keputusanmu langsung tepat."),
  ["raka"]=(new[]{"Kamu mengubah ruangan dan petunjuknya. Kamu tidak mencoba mengubah aku.","Sebagian besar jelas. Ada beberapa bagian yang membuatku berhenti untuk menebak.","Masih banyak yang membuatku menebak. Aku lebih suka kita mengulanginya pelan-pelan."},"Aku ingat persis tadi kamu memilih {0} lalu mengubahnya setelah tahu akibatnya.","Aku menghitungnya. Semua keputusanmu tepat pada percobaan pertama."),
  ["sari"]=(new[]{"Ibu bisa jalan sendiri sampai ujung dan masih sempat duduk. Terima kasih sudah teliti, Nak.","Jalannya sudah lebih enak, Nak. Masih ada satu dua tempat yang membuat Ibu ragu.","Ibu tadi masih sering berhenti, Nak. Tidak apa-apa, kita benahi lagi sama-sama."},"Yang paling Ibu ingat, tadi kamu sempat memilih {0} lalu membetulkannya sendiri.","Pilihanmu langsung tepat semua. Ibu sampai heran.")};
 /// Bagian yang paling banyak dicoba, atau null bila semuanya langsung tepat.
 public static Jejak Terberat(IEnumerable<Jejak> J)=>J.Where(j=>!j.Langsung&&j.dulu!=null).OrderByDescending(j=>j.coba).FirstOrDefault();
 public static string Tuan(string tokoh,int rata,int target,IReadOnlyList<Jejak> J){var(k,ingat,mulus)=K[tokoh];var b=Terberat(J);return k[rata>=90?0:rata>=target?1:2]+" "+(b!=null?string.Format(ingat,Kutip(b.dulu)):J.All(j=>j.Langsung)?mulus:"");}
 /// Pilihan pemain sebagai kutipan: tanpa tanda kutip ganda di dalamnya dan tanpa huruf besar di depan.
 public static string Kutip(string s){s=s.Trim().Replace("\"","");s=s.TrimEnd('.');return s.Length==0?s:$"\"{s}\"";}
}
}
