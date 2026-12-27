using System;
using System.Collections.Generic;
using System.Linq;

namespace RWB.Aturan
{
    // Satu aturan untuk semua misi: hambatan = selisih antara kebutuhan seseorang dan sifat ruas yang ia lalui.
    public enum Halangan { Tidak, Undakan, Dahan, Sempit, Air, Gelap, TanpaTepi, Ditutup, Loker, Pegangan, KursiEvakuasi, AnakTangga, Motor }

    public class Ruas
    {
        public string kode, dari, ke, nama;
        public int langkah = 1, undakan, lebar = 200;
        public int[] air = { 0, 0, 0, 0 };
        public string Seberang(string x) => x == dari ? ke : x == ke ? dari : null;
    }

    public class Orang
    {
        public string id;
        public int undakan = 99, lebar = 60, air = 10, jauh = 9;
        public bool tepi;
    }

    public class Keadaan
    {
        public int t;
        public HashSet<string> sudah = new(), belumTahu = new();
        public SortedDictionary<string, string> letak = new();
        /// Langkah yang sudah ditempuh orang yang jarak jalannya terbatas (kondisi sementara: lelah).
        public SortedDictionary<string, int> lelah = new();
        public Keadaan Salin() => new() { t = t, sudah = new(sudah), belumTahu = new(belumTahu), letak = new(letak), lelah = new(lelah) };
        /// Waktu tiba yang sudah lewat tidak berpengaruh lagi, jadi disamakan.
        internal string Kunci(int tiba) => (tiba <= t ? 0 : tiba) + "|" + string.Join(",", sudah.OrderBy(x => x)) + "|" + string.Join(",", belumTahu.OrderBy(x => x)) + "|" + string.Join(",", letak.Values) + "|" + string.Join(",", lelah.Values);
    }

    /// Urut dari yang paling bebas. Bukan skor: tiap status punya tindakan sendiri.
    public enum Status { Layak, Informasi, Pendamping, TidakLayak }

    /// Kelayakan satu ruas untuk satu orang pada satu langkah. Empat bagiannya dinilai sendiri-sendiri dan tidak pernah dijumlahkan.
    public class NilaiRuas
    {
        public Status status;
        public List<Halangan> keselamatan, akses;
        public List<string> informasi;
        public bool cukupDikawal;
        public int langkah;
    }

    public class Rute { public int tiba; public List<Ruas> ruas = new(); }

    public class Hasil { public double acak; public int tercepat = -1; public List<string> urutan = new(); public bool Bisa => tercepat >= 0; }

    public abstract class Medan
    {
        public List<Ruas> ruas = new();
        public Dictionary<string, Orang> orang = new();
        public Dictionary<string, int> biaya = new();
        public string tujuan;
        public int perFase, faseAwal = 1, batas;

        public int Fase(int t) => Math.Min(4, faseAwal + t / perFase);
        public int SisaFase(int t) => perFase - t % perFase;
        public Ruas Cari(string kode) => ruas.First(r => r.kode == kode);

        /// Semua hambatan yang ditemui n bila melewati r mulai langkah t bersama grup. Satu saja sudah membuat ruas ditolak; tidak ada penalti biaya.
        public abstract IEnumerable<Halangan> Daftar(Ruas r, string n, Keadaan s, int t, ICollection<string> grup, bool dikawal);
        /// Hambatan pertama, atau Tidak bila ruas layak.
        public Halangan Periksa(Ruas r, string n, Keadaan s, int t, ICollection<string> grup, bool dikawal) => Daftar(r, n, s, t, grup, dikawal).FirstOrDefault();
        bool Berkurang(string a, Ruas r, string n, Keadaan s) { var b = s.Salin(); b.sudah.Add(a); return Daftar(r, n, b, s.t, new[] { n }, false).Count() < Daftar(r, n, s, s.t, new[] { n }, false).Count(); }
        /// Hal yang harus disampaikan sebelum n berangkat walau ruasnya bisa dilalui. Tidak menolak ruas.
        protected virtual IEnumerable<string> Kabar(Ruas r, string n, Keadaan s, int t) { yield break; }
        static bool SoalAkses(Halangan h) => h is Halangan.Undakan or Halangan.Sempit or Halangan.TanpaTepi or Halangan.AnakTangga or Halangan.KursiEvakuasi or Halangan.Motor;
        /// Status ruas r bagi n bila ia masuk pada langkah t.
        public NilaiRuas Nilai(Ruas r, string n, Keadaan s, int t)
        {
            var h = Daftar(r, n, s, t, new[] { n }, false).ToList(); var info = Kabar(r, n, s, t).ToList();
            bool dikawal = h.Count > 0 && !Daftar(r, n, s, t, new[] { n, "luna" }, true).Any();
            return new NilaiRuas { keselamatan = h.Where(x => !SoalAkses(x)).ToList(), akses = h.Where(SoalAkses).ToList(), informasi = info, cukupDikawal = dikawal, langkah = r.langkah, status = h.Count > 0 ? dikawal ? Status.Pendamping : Status.TidakLayak : info.Count > 0 ? Status.Informasi : Status.Layak };
        }
        /// Langkah pertama pada fase f, atau sekarang bila fasenya sudah berjalan.
        public int AwalFase(int f, int kini) => Math.Max(kini, (f - faseAwal) * perFase);

        /// Orang yang hambatannya berkurang bila tindakan a selesai. Satu perbaikan bisa membantu beberapa orang.
        public List<string> Terbantu(string a, Keadaan s) => s.letak.Where(p => p.Value != tujuan && ruas.Any(r => Berkurang(a, r, p.Key, s))).Select(p => p.Key).ToList();
        /// Pekerjaan yang masih diperlukan n di sederet ruas, beserta jumlah langkahnya.
        public (List<string> kerja, int langkah) Kebutuhan(string n, string deret, Keadaan s) { var k = biaya.Keys.Where(a => BolehTindakan(a, s) && deret.Split(' ').Any(c => Berkurang(a, Cari(c), n, s))).ToList(); return (k, k.Sum(a => biaya[a])); }
        /// Memindahkan n lewat r. Yang jarak jalannya terbatas ikut lelah, juga saat dikawal.
        public void Pindahkan(string n, Ruas r, Keadaan s) { s.letak[n] = r.Seberang(s.letak[n]); if (orang[n].jauh >= 9) return; if (s.letak[n] == tujuan) s.lelah.Remove(n); else s.lelah[n] = Math.Min(orang[n].jauh, (s.lelah.TryGetValue(n, out int l) ? l : 0) + r.langkah); }
        public virtual bool BolehTindakan(string a, Keadaan s) => biaya.ContainsKey(a) && !s.sudah.Contains(a);
        public virtual bool BisaDikawal(string n, Keadaan s) => !s.belumTahu.Contains(n);
        protected virtual bool SearahSaja => false;

        IEnumerable<(Ruas r, string ke)> Dari(string x) => ruas.Where(r => r.dari == x || !SearahSaja && r.ke == x).Select(r => (r, r.Seberang(x)));

        /// Rute tercepat yang bisa dilalui sendiri, atau null.
        public Rute Mandiri(string n, Keadaan s)
        {
            var antre = new List<(string x, int t, int jauh, List<Ruas> lewat)> { (s.letak[n], s.t, s.lelah.TryGetValue(n, out int l) ? l : 0, new()) };
            var pernah = new HashSet<string>();
            while (antre.Count > 0)
            {
                int k = 0;
                for (int i = 1; i < antre.Count; i++) if (antre[i].t < antre[k].t) k = i;
                var q = antre[k]; antre.RemoveAt(k);
                if (q.x == tujuan) return new Rute { tiba = q.t, ruas = q.lewat };
                if (!pernah.Add(q.x)) continue;
                foreach (var (r, ke) in Dari(q.x))
                    if (q.jauh + r.langkah <= orang[n].jauh && Periksa(r, n, s, q.t, new[] { n }, false) == Halangan.Tidak)
                        antre.Add((ke, q.t + r.langkah, q.jauh + r.langkah, new(q.lewat) { r }));
            }
            return null;
        }

        /// Semua tindakan yang mungkin dari satu keadaan.
        IEnumerable<(Keadaan s, int tiba, string nama)> Lanjut(Keadaan s, int tb)
        {
            var sisa = s.letak.Where(p => p.Value != tujuan).Select(p => p.Key).ToList();
            foreach (var n in sisa.Where(n => !s.belumTahu.Contains(n)))
            {
                var r = Mandiri(n, s);
                if (r != null && r.tiba <= batas) { var b = s.Salin(); b.letak[n] = tujuan; yield return (b, Math.Max(tb, r.tiba), n + " mandiri"); }
            }
            foreach (var a in biaya.Keys.Where(a => BolehTindakan(a, s))) { var b = s.Salin(); b.sudah.Add(a); b.t += biaya[a]; yield return (b, tb, a); }
            foreach (var n in s.belumTahu) { var b = s.Salin(); b.belumTahu.Remove(n); b.t++; yield return (b, tb, "kabari " + n); }
            foreach (var r in ruas)
                foreach (var asal in SearahSaja ? new[] { r.dari } : new[] { r.dari, r.ke })
                {
                    var di = sisa.Where(n => s.letak[n] == asal && BisaDikawal(n, s)).ToList();
                    if (di.Count == 0) continue;
                    var ok = di.Where(n => Periksa(r, n, s, s.t, di, true) == Halangan.Tidak).ToList();
                    if (ok.Count == 0) continue;
                    var b = s.Salin(); foreach (var n in ok) Pindahkan(n, r, b); b.t += r.langkah;
                    yield return (b, tb, "kawal " + string.Join("+", ok) + " " + r.nama);
                }
        }
        bool Semua(Keadaan s) => s.letak.Values.All(x => x == tujuan);

        /// Menghitung juga peluang pemain yang bertindak acak. Mencoba SEMUA urutan: hanya untuk medan kecil (misi 2).
        public Hasil Selesaikan(Keadaan awal)
        {
            var ingat = new Dictionary<string, Hasil>();
            Hasil Jalan(Keadaan s, int tb)
            {
                if (Semua(s)) { int d = Math.Max(s.t, tb); return d <= batas ? new Hasil { acak = 1, tercepat = d } : new Hasil(); }
                var kunci = s.t + "|" + s.Kunci(tb);
                if (ingat.TryGetValue(kunci, out var ada)) return ada;
                var h = new Hasil(); double jumlah = 0; int n0 = 0;
                foreach (var (b, tb2, nama) in Lanjut(s, tb))
                {
                    if (b.t > batas) continue;
                    var r = Jalan(b, tb2); jumlah += r.acak; n0++;
                    if (r.Bisa && (!h.Bisa || r.tercepat < h.tercepat)) { h.tercepat = r.tercepat; h.urutan = new List<string> { nama }; h.urutan.AddRange(r.urutan); }
                }
                h.acak = n0 > 0 ? jumlah / n0 : 0;
                return ingat[kunci] = h;
            }
            return Jalan(awal, 0);
        }

        /// Langkah paling sedikit ke tujuan andai tidak ada hambatan.
        Dictionary<string, int> Jarak()
        {
            var d = new Dictionary<string, int> { [tujuan] = 0 };
            for (bool ubah = true; ubah;) { ubah = false; foreach (var r in ruas) foreach (var x in SearahSaja ? new[] { r.dari } : new[] { r.dari, r.ke }) if (d.TryGetValue(r.Seberang(x), out int k) && (!d.TryGetValue(x, out int l) || k + r.langkah < l)) { d[x] = k + r.langkah; ubah = true; } }
            return d;
        }

        class Jejak { public string nama; public Jejak dari; }
        /// Urutan tercepat saja (A*): keadaan diolah menurut perkiraan waktu selesai terkecil. Keadaan yang sama tidak pernah lebih baik bila dicapai lebih lambat, karena air hanya naik dan tangga hanya ditutup.
        public Hasil Tercepat(Keadaan awal, int tiba = 0, Func<bool> batal = null)
        {
            var jarak = Jarak(); int Kira(Keadaan s, int tb) { int h = 0; foreach (var (n, x) in s.letak.Select(p => (p.Key, p.Value))) if (x != tujuan) h = Math.Max(h, (jarak.TryGetValue(x, out int d) ? d : 999) + (BisaDikawal(n, s) ? 0 : 1)); return Math.Max(s.t + h, tb); }
            var ember = Enumerable.Range(0, batas + 1).Select(_ => new List<(Keadaan s, int tb, Jejak j)>()).ToArray(); var pernah = new Dictionary<string, int>(); int f0 = Kira(awal, tiba);
            if (f0 <= batas) ember[f0].Add((awal, tiba, null));
            for (int f = f0; f <= batas; f++)
                for (int i = 0; i < ember[f].Count; i++)
                {
                    if (batal?.Invoke() == true) return new Hasil();
                    var (s, tb, j) = ember[f][i]; ember[f][i] = default; var kunci = s.Kunci(tb); if (pernah.TryGetValue(kunci, out int dulu) && dulu <= s.t) continue; pernah[kunci] = s.t;
                    if (Semua(s)) { var h = new Hasil { tercepat = f }; for (; j != null; j = j.dari) h.urutan.Insert(0, j.nama); return h; }
                    foreach (var (b, tb2, nama) in Lanjut(s, tb)) { int g = Kira(b, tb2); if (g <= batas) ember[g].Add((b, tb2, new Jejak { nama = nama, dari = j })); }
                }
            return new Hasil();
        }
    }

    /// Rute luar kampus: prototipe dan misi 3.
    /// F Gedung F, G Selasar Gedung G, K Kantin, V Gerbang BNI, L Perpustakaan, B Bundaran, R Rumah Layanan, S Samantha Krida.
    public class MedanKampus : Medan
    {
        public static readonly Dictionary<string, string> NamaTitik = new() { ["F"] = "Gedung F", ["G"] = "Selasar Gedung G", ["K"] = "Kantin FILKOM", ["V"] = "Gerbang BNI", ["L"] = "Perpustakaan", ["B"] = "Bundaran UB", ["R"] = "Rumah Layanan", ["S"] = "Samantha Krida" };
        static readonly int[] Mampet = { 0, 15, 30, 50 };
        public bool padam, dahan;

        public MedanKampus(int perFase)
        {
            this.perFase = perFase;
            void T(string k, string nama, int langkah, int undakan, int lebar, params int[] air) => ruas.Add(new Ruas { kode = k, dari = k[..1], ke = k[1..], nama = nama, langkah = langkah, undakan = undakan, lebar = lebar, air = air });
            T("FG", "Jalan depan FILKOM", 1, 0, 120, 0, 0, 5, 30);
            T("GR", "Tangga pintas", 1, 60, 120, 0, 0, 5, 30);
            T("GK", "Jalan ke kantin", 1, 0, 200, 0, 5, 20, 40);
            T("KR", "Trotoar Jalan Samantha Krida", 1, 14, 200, 0, 5, 20, 40);
            T("FL", "Jalur belakang", 1, 0, 80, 0, 0, 0, 20);
            T("LB", "Jalur portal motor", 1, 0, 80, 0, 0, 0, 20);
            T("BR", "Jalur Bundaran", 2, 0, 120, 0, 0, 5, 25);
            T("VK", "Jalan Gerbang BNI", 1, 0, 120, 0, 8, 25, 50);
            T("RS", "Jalan ke Samantha Krida", 1, 0, 200, 0, 0, 5, 20);
            foreach (var o in new[] { new Orang { id = "alex", undakan = 2, lebar = 92 }, new Orang { id = "luna", tepi = true }, new Orang { id = "mika" }, new Orang { id = "sari", undakan = 5, lebar = 70, jauh = 3 } }) orang[o.id] = o;
        }

        public static MedanKampus Prototipe(int perFase) => new(perFase) { tujuan = "R", batas = 3 * perFase, biaya = new() { ["ramp"] = 2, ["selokan"] = 1, ["motor"] = 1, ["portal"] = 1 } };
        public static MedanKampus Misi3(int perFase) => new(perFase) { faseAwal = 2, tujuan = "S", batas = 2 * perFase, padam = true, dahan = true, biaya = new() { ["ramp"] = 2, ["selokan"] = 1, ["motor"] = 1, ["portal"] = 1, ["lampu"] = 1, ["dahan"] = 2 } };
        public static Keadaan AwalMisi3(IEnumerable<string> persiapan, bool kanalTeks)
        {
            var s = new Keadaan { letak = new() { ["alex"] = "F", ["luna"] = "L", ["mika"] = "V", ["sari"] = "K" }, sudah = new(persiapan) };
            if (!kanalTeks) s.belumTahu.Add("mika");
            return s;
        }

        public int Undakan(Ruas r, Keadaan s) => r.kode == "KR" && s.sudah.Contains("ramp") ? 0 : r.undakan;
        public int Lebar(Ruas r, Keadaan s) => r.kode == "FL" && s.sudah.Contains("motor") || r.kode == "LB" && s.sudah.Contains("portal") ? 120 : r.lebar;
        public int Air(Ruas r, Keadaan s, int fase) => (r.kode == "KR" && !s.sudah.Contains("selokan") ? Mampet : r.air)[fase - 1];
        public bool Gelap(Ruas r, Keadaan s) => padam && r.kode is "FL" or "LB" && padam && !s.sudah.Contains("lampu");
        public bool AdaDahan(Ruas r, Keadaan s) => r.kode == "KR" && dahan && !s.sudah.Contains("dahan");

        public override IEnumerable<Halangan> Daftar(Ruas r, string n, Keadaan s, int t, ICollection<string> grup, bool dikawal)
        {
            var p = orang[n];
            if (Undakan(r, s) > p.undakan) yield return Halangan.Undakan;
            if (AdaDahan(r, s) && p.undakan < 40) yield return Halangan.Dahan;
            if (Lebar(r, s) < p.lebar) yield return Halangan.Sempit;
            if (Air(r, s, Fase(t + r.langkah - 1)) > p.air) yield return Halangan.Air; // air hanya naik, jadi langkah terakhir yang terdalam
            if (Gelap(r, s) && !grup.Contains("luna")) yield return Halangan.Gelap;
            if (r.kode == "BR" && p.tepi && !dikawal) yield return Halangan.TanpaTepi;
        }

        protected override IEnumerable<string> Kabar(Ruas r, string n, Keadaan s, int t)
        {
            int air = Air(r, s, Fase(t + r.langkah - 1)), u = Undakan(r, s);
            if (air > 0) yield return n == "alex" ? $"air {air} cm, periksa dalamnya dan permukaannya dulu" : n == "sari" ? $"air {air} cm, lantainya licin" : $"air {air} cm, sebutkan letaknya";
            if (n == "luna" && u > 0) yield return $"ada undakan {u} cm, sebutkan naik atau turun";
            if (n == "luna" && (r.kode == "FL" && s.sudah.Contains("motor") || r.kode == "LB" && s.sudah.Contains("portal"))) yield return "tata letaknya baru berubah";
            if (n == "mika" && Gelap(r, s)) yield return "bawa senter supaya tulisan terbaca";
        }
    }

    /// Misi 2: gempa di Gedung F. Titik "4", "2", "1" = lantai, "T" = titik kumpul.
    public class MedanGedung : Medan
    {
        protected override bool SearahSaja => true;
        public MedanGedung(int perFase)
        {
            this.perFase = perFase; tujuan = "T"; batas = 3 * perFase;
            void T(string dari, string ke, int langkah, string nama) => ruas.Add(new Ruas { kode = dari + ke + nama[^1], dari = dari, ke = ke, langkah = langkah, nama = nama });
            T("4", "2", 2, "Tangga Barat"); T("4", "2", 1, "Tangga Timur"); T("2", "1", 1, "Tangga Barat"); T("2", "1", 1, "Tangga Timur"); T("1", "T", 1, "Pintu depan"); T("1", "T", 1, "Ramp samping");
            foreach (var n in new[] { "alex", "luna", "raka", "mika" }) orang[n] = new Orang { id = n };
            biaya = new() { ["kursi"] = 2, ["latih"] = 1, ["loker"] = 1, ["motorRamp"] = 1 };
        }

        public static Keadaan Awal(bool mikaTahu)
        {
            var s = new Keadaan { letak = new() { ["alex"] = "4", ["luna"] = "4", ["raka"] = "4", ["mika"] = "2" }, belumTahu = new() { "raka", "mika" } };
            if (mikaTahu) s.belumTahu.Remove("mika");
            return s;
        }

        public bool TimurDitutup(int t) => t >= 2 * perFase;
        public override bool BolehTindakan(string a, Keadaan s) => base.BolehTindakan(a, s) && (a != "latih" || s.sudah.Contains("kursi"));
        public override bool BisaDikawal(string n, Keadaan s) => n != "mika" || !s.belumTahu.Contains(n); // Raka bisa langsung didampingi dengan instruksi pendek

        public override IEnumerable<Halangan> Daftar(Ruas r, string n, Keadaan s, int t, ICollection<string> grup, bool dikawal)
        {
            if (r.nama == "Tangga Timur")
            {
                if (t + r.langkah > 2 * perFase) yield return Halangan.Ditutup;
                if (r.dari == "4" && !s.sudah.Contains("loker")) yield return Halangan.Loker;
                if (n == "luna" && !dikawal) yield return Halangan.Pegangan;
            }
            if (n != "alex") yield break;
            if (r.nama.StartsWith("Tangga")) { if (!(s.sudah.Contains("kursi") && s.sudah.Contains("latih") && dikawal)) yield return Halangan.KursiEvakuasi; }
            else if (r.nama == "Pintu depan") yield return Halangan.AnakTangga;
            else if (!s.sudah.Contains("motorRamp")) yield return Halangan.Motor;
        }
    }
}
