using System.Collections.Generic;
using System.Linq;

namespace RWB.Aturan
{
    public enum Kanal { Suara, Visual, Tulisan, Langsung }

    /// Satu alat peringatan yang dipasang di misi 1.
    public class Alat
    {
        public string jenis; public string[] di; public int poin; public Kanal kanal; public bool listrik;
        public string Nama => jenis + (di.Length > 0 ? " di " + string.Join(" dan ", di.Select(x => MedanKampus.NamaTitik[x])) : "");
    }

    public class Penerima { public string id, di; public Kanal[] paham; public bool ponsel; }

    /// Misi 1: pesan sampai bila kanalnya menjangkau lokasi seseorang dan ia memahami bentuk pesannya.
    public static class Peringatan
    {
        public const int Anggaran = 5;
        public static readonly string[] Lokasi = { "V", "K", "G", "F", "L", "B" };
        static readonly Dictionary<string, string> Sekitar = new() { ["V"] = "VK", ["K"] = "KVG", ["G"] = "GKF", ["F"] = "FGL", ["L"] = "LFB", ["B"] = "BL" };
        public static readonly Penerima[] Orang =
        {
            new() { id = "mika", di = "V", paham = new[] { Kanal.Visual, Kanal.Tulisan }, ponsel = true },
            new() { id = "raka", di = "L", paham = new[] { Kanal.Visual, Kanal.Tulisan }, ponsel = true },
            new() { id = "luna", di = "L", paham = new[] { Kanal.Suara, Kanal.Tulisan }, ponsel = true },
            new() { id = "alex", di = "F", paham = new[] { Kanal.Suara, Kanal.Visual, Kanal.Tulisan }, ponsel = true },
            new() { id = "sari", di = "K", paham = new[] { Kanal.Suara, Kanal.Visual } },
            new() { id = "darto", di = "B", paham = new[] { Kanal.Suara, Kanal.Visual } }
        };
        public static readonly Alat Sirene = new() { jenis = "sirene", di = new[] { "G", "F", "L", "B" }, kanal = Kanal.Suara, listrik = true };

        public static bool Berdekatan(string a, string b) => a != b && Sekitar[a].Contains(b);
        public static Alat Lampu(string z) => new() { jenis = "lampu", di = new[] { z }, poin = 1, kanal = Kanal.Visual, listrik = true };
        public static Alat Pelantang(string z) => new() { jenis = "pelantang", di = new[] { z }, poin = 1, kanal = Kanal.Suara };
        public static Alat Papan(string z) => new() { jenis = "papan", di = new[] { z }, poin = 1, kanal = Kanal.Visual };
        public static Alat Relawan(string a, string b) => new() { jenis = "relawan", di = new[] { a, b }, poin = 1, kanal = Kanal.Langsung };
        public static Alat Teks() => new() { jenis = "teks", di = new string[0], poin = 2, kanal = Kanal.Tulisan };

        public static bool Menjangkau(Alat a, string z) => a.jenis is "lampu" or "pelantang" ? Sekitar[a.di[0]].Contains(z) : a.di.Contains(z);
        public static bool Sampai(Alat a, Penerima p, bool padam) => !(padam && a.listrik) && (a.jenis == "teks" ? p.ponsel && p.paham.Contains(Kanal.Tulisan) : Menjangkau(a, p.di) && (a.kanal == Kanal.Langsung || p.paham.Contains(a.kanal)));
        /// Kanal yang benar-benar sampai ke p (sirene bawaan ikut dihitung).
        public static HashSet<Kanal> KanalSampai(IEnumerable<Alat> alat, Penerima p, bool padam) => new(alat.Append(Sirene).Where(a => Sampai(a, p, padam)).Select(a => a.kanal));
        public static bool Lulus(IEnumerable<Alat> alat, bool padam) => Orang.All(p => KanalSampai(alat, p, padam).Count > 0);
        public static bool Bonus(IEnumerable<Alat> alat) => Orang.All(p => KanalSampai(alat, p, false).Count > 1);
        public static IEnumerable<Alat> Semua()
        {
            foreach (var z in Lokasi) { yield return Lampu(z); yield return Pelantang(z); yield return Papan(z); }
            yield return Teks();
            for (int i = 0; i < Lokasi.Length; i++) for (int j = i + 1; j < Lokasi.Length; j++) if (Berdekatan(Lokasi[i], Lokasi[j])) yield return Relawan(Lokasi[i], Lokasi[j]);
        }
    }

    /// Misi 3 bagian B: tujuh fasilitas di delapan titik Samantha Krida. Jalur masuk harus tetap kosong.
    public static class Berlindung
    {
        public class Titik { public string id, nama; public bool rata, lebar, terang, listrik, bising, toilet, terlihat; }
        public class Fasilitas { public string id, nama, penguji; public (string kata, System.Func<Titik, bool> cek)[] syarat; }
        static Titik T(string id, string nama, string sifat) => new() { id = id, nama = nama, rata = sifat[0] == '1', lebar = sifat[1] == '1', terang = sifat[2] == '1', listrik = sifat[3] == '1', bising = sifat[4] == '1', toilet = sifat[5] == '1', terlihat = sifat[6] == '1' };
        public static readonly Titik[] Tempat =
        {
            T("pintu_utama", "Pintu utama", "1110101"), T("tengah_aula", "Tengah aula", "1111101"), T("sisi_toilet", "Sisi dekat toilet foyer", "1110010"), T("pojok_tribun", "Pojok bawah tribun", "1000000"),
            T("panggung", "Panggung", "0111101"), T("ruang_konsumsi", "Ruang konsumsi", "1111000"), T("teras_kanopi", "Teras kanopi", "1110100"), T("jalur_masuk", "Jalur masuk", "1110111")
        };
        static readonly (string, System.Func<Titik, bool>) Rata = ("lantai rata", t => t.rata), Lebar = ("cukup lebar", t => t.lebar), Terang = ("terang", t => t.terang);
        public static readonly Fasilitas[] Daftar =
        {
            new() { id = "istirahat", nama = "Area istirahat kursi roda", penguji = "alex", syarat = new[] { Rata, Lebar, ("dekat toilet aksesibel", t => t.toilet) } },
            new() { id = "papan", nama = "Papan informasi", penguji = "mika", syarat = new[] { Terang, ("terlihat semua orang", t => t.terlihat) } },
            new() { id = "pengeras", nama = "Pengeras suara", penguji = "luna", syarat = new (string, System.Func<Titik, bool>)[] { ("di tempat ramai atau terlihat semua orang", t => t.terlihat || t.bising) } },
            new() { id = "kesehatan", nama = "Pos kesehatan", penguji = "sari", syarat = new[] { Rata, Lebar, Terang } },
            new() { id = "tenang", nama = "Area tenang", penguji = "raka", syarat = new (string, System.Func<Titik, bool>)[] { ("tidak bising", t => !t.bising) } },
            new() { id = "isidaya", nama = "Isi daya alat bantu", penguji = "alex", syarat = new[] { Rata, ("dekat stopkontak genset", t => t.listrik) } },
            new() { id = "komunikasi", nama = "Meja komunikasi", penguji = "mika", syarat = new[] { Rata, Terang } }
        };
        /// Syarat yang belum terpenuhi; kosong berarti cocok.
        public static List<string> Kurang(Fasilitas f, Titik t) => f.syarat.Where(s => !s.cek(t)).Select(s => s.kata).ToList();
        /// Uji jalan: daftar (fasilitas, keluhan). Kosong berarti tidak ada yang terhalang.
        public static List<(string fasilitas, string sebab)> Uji(IDictionary<string, string> letak)
        {
            var h = new List<(string, string)>();
            foreach (var f in Daftar)
            {
                if (!letak.TryGetValue(f.id, out var di)) { h.Add((f.id, "belum ditempatkan")); continue; }
                if (di == "jalur_masuk") { h.Add((f.id, "menutup jalur masuk")); continue; }
                foreach (var k in Kurang(f, Tempat.First(t => t.id == di))) h.Add((f.id, "belum " + k));
            }
            return h;
        }
    }

    /// Hari Perbaikan: 3 poin yang manfaatnya terbawa ke misi 3.
    public static class Perbaikan
    {
        public const int Poin = 3;
        public static readonly (string id, string nama, int poin, string oleh, string manfaat)[] Daftar =
        {
            ("ramp", "Ramp di trotoar", 2, "alex", "Jalan Samantha Krida bisa dilalui roda dan alat bantu jalan"), ("selokan", "Selokan dibersihkan", 1, "darto", "Genangan datang satu fase lebih lambat"),
            ("motor", "Parkir motor dipindah", 1, "bima", "Jalur belakang cukup lebar"), ("portal", "Portal motor dibuka", 1, "luna", "Jalur dari Perpustakaan ke Bundaran cukup lebar"), ("lampu", "Lampu darurat", 1, "mika", "Jalur belakang aman saat listrik padam")
        };
        public static int Jumlah(IEnumerable<string> pilih) => Daftar.Where(d => pilih.Contains(d.id)).Sum(d => d.poin);
    }

    /// Nilai akhir misi. Waktu dan banyaknya bantuan tidak dinilai.
    public class Nilai
    {
        public float k = 100, a = 100, c = 100, d = 100;
        public int Total => (int)System.Math.Round(k * .3f + a * .3f + c * .2f + d * .2f);
        public string Predikat => Total >= 90 ? "Sangat baik" : Total >= 80 ? "Baik" : Total >= 65 ? "Cukup" : "Perlu evaluasi";
        public static float Persen(int benar, int semua) => semua == 0 ? 100 : 100f * benar / semua;
    }
}
