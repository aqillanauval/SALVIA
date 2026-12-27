using System.Collections.Generic;
using System.Linq;
using NUnit.Framework;
using RWB.Aturan;

/// Angka di sini berasal dari tabel GDD; kalau aturan berubah, tabel GDD juga harus berubah.
public class TesAturan
{
    static MedanKampus Proto(params string[] boleh) { var m = MedanKampus.Prototipe(4); m.biaya = m.biaya.Where(b => boleh.Contains(b.Key)).ToDictionary(b => b.Key, b => b.Value); return m; }
    static Keadaan AlexDiF(params string[] sudah) => new() { letak = new() { ["alex"] = "F" }, sudah = new(sudah) };

    [Test] public void PrototipeRampDanSelokan() { Assert.AreEqual(6, Proto("ramp", "selokan").Tercepat(AlexDiF()).tercepat); Assert.AreEqual(3, Proto().Tercepat(AlexDiF("ramp", "selokan")).tercepat); }
    [Test] public void PrototipeJalurBelakang() => Assert.AreEqual(6, Proto("motor", "portal").Tercepat(AlexDiF()).tercepat);
    [Test] public void PrototipeTanpaPerbaikanBuntu() { Assert.IsFalse(Proto().Tercepat(AlexDiF()).Bisa); Assert.IsFalse(Proto("motor").Tercepat(AlexDiF()).Bisa); }

    [Test] public void Misi2SesuaiTabel()
    {
        var m = new MedanGedung(4); var h = m.Selesaikan(MedanGedung.Awal(false));
        Assert.AreEqual(9, h.tercepat); Assert.AreEqual(.20, h.acak, .03);
        Assert.AreEqual(8, m.Selesaikan(MedanGedung.Awal(true)).tercepat);
        Assert.AreEqual(.82, new MedanGedung(5).Selesaikan(MedanGedung.Awal(false)).acak, .03);
        m.biaya.Remove("motorRamp"); Assert.IsFalse(m.Selesaikan(MedanGedung.Awal(false)).Bisa);
    }
    [Test] public void Misi2SyaratJalur()
    {
        var m = new MedanGedung(4); var s = MedanGedung.Awal(false); Ruas R(string dari, string nama) => m.ruas.First(r => r.dari == dari && r.nama == nama); Halangan P(string dari, string nama, string n, bool kawal, int t = 0) => m.Periksa(R(dari, nama), n, s, t, new[] { n }, kawal);
        Assert.AreEqual(Halangan.Tidak, P("4", "Tangga Barat", "luna", false)); Assert.AreEqual(Halangan.KursiEvakuasi, P("4", "Tangga Barat", "alex", true)); Assert.AreEqual(Halangan.Loker, P("4", "Tangga Timur", "raka", true));
        Assert.AreEqual(Halangan.Pegangan, P("2", "Tangga Timur", "luna", false)); Assert.AreEqual(Halangan.Ditutup, P("2", "Tangga Timur", "mika", false, 8)); Assert.AreEqual(Halangan.AnakTangga, P("1", "Pintu depan", "alex", true)); Assert.AreEqual(Halangan.Motor, P("1", "Ramp samping", "alex", true));
    }

    [TestCase("", 11, 10)] [TestCase("ramp,selokan", 6, 6)] [TestCase("ramp,motor", 7, 7)] [TestCase("ramp,portal", 7, 7)] [TestCase("ramp,lampu", 7, 7)] [TestCase("motor,portal,lampu", 8, 7)] [TestCase("selokan,motor,portal", 9, 7)] [TestCase("selokan,motor,lampu", 9, 7)] [TestCase("selokan,portal,lampu", 9, 7)]
    public void Misi3SesuaiTabel(string siap, int tanpaTeks, int denganTeks)
    {
        var p = siap.Split(',').Where(x => x != ""); var m = MedanKampus.Misi3(6);
        Assert.AreEqual(tanpaTeks, m.Tercepat(MedanKampus.AwalMisi3(p, false)).tercepat); Assert.AreEqual(denganTeks, m.Tercepat(MedanKampus.AwalMisi3(p, true)).tercepat);
    }

    [Test] public void Misi1Kombinasi()
    {
        var semua = Peringatan.Semua().ToArray(); int total = 0, lulus = 0, rapuh = 0; var pilih = new List<Alat>();
        void Coba(int i, int poin) { if (poin == Peringatan.Anggaran) { total++; if (Peringatan.Lulus(pilih, true)) lulus++; else if (Peringatan.Lulus(pilih, false)) rapuh++; return; } for (int k = i; k < semua.Length; k++) if (poin + semua[k].poin <= Peringatan.Anggaran) { pilih.Add(semua[k]); Coba(k + 1, poin + semua[k].poin); pilih.RemoveAt(pilih.Count - 1); } }
        Coba(0, 0); Assert.AreEqual(35420, total); Assert.AreEqual(8, 100.0 * lulus / total, 1); Assert.AreEqual(43, 100.0 * rapuh / total, 1);
        CollectionAssert.AreEquivalent(new[] { "mika", "raka", "sari" }, Peringatan.Orang.Where(o => Peringatan.KanalSampai(new Alat[0], o, false).Count == 0).Select(o => o.id));
    }

    [Test] public void BerlindungAda16Susunan()
    {
        int sah = 0; var letak = new Dictionary<string, string>(); var dipakai = new HashSet<string>();
        void Coba(int i) { if (i == Berlindung.Daftar.Length) { if (Berlindung.Uji(letak).Count == 0) sah++; return; } foreach (var t in Berlindung.Tempat) if (dipakai.Add(t.id)) { letak[Berlindung.Daftar[i].id] = t.id; Coba(i + 1); dipakai.Remove(t.id); } }
        Coba(0); Assert.AreEqual(16, sah);
    }

    [Test] public void SemuaPerbaikanTigaPoinBisaMenang()
    {
        var d = Perbaikan.Daftar; int n = 0; var m = MedanKampus.Misi3(6);
        for (int b = 0; b < 32; b++) { var p = d.Where((_, i) => (b >> i & 1) == 1).Select(x => x.id).ToArray(); if (Perbaikan.Jumlah(p) != Perbaikan.Poin) continue; n++; Assert.IsTrue(m.Tercepat(MedanKampus.AwalMisi3(p, false)).Bisa, string.Join("+", p)); }
        Assert.AreEqual(8, n);
    }

    [Test] public void Penilaian() { Assert.AreEqual("Sangat baik", new Nilai().Predikat); Assert.AreEqual(70, new Nilai { k = 0 }.Total); Assert.AreEqual("Cukup", new Nilai { k = 0 }.Predikat); }

    // ---- ACCESS LAB
    [Test] public void BraillePolaTiapDekade()
    {
        Assert.AreEqual("1", Braille.Sebut(Braille.Titik('A'))); Assert.AreEqual("1-3", Braille.Sebut(Braille.Titik('K'))); Assert.AreEqual("1-3-6", Braille.Sebut(Braille.Titik('U')));
        Assert.AreEqual("1-3-4-6", Braille.Sebut(Braille.Titik('X'))); Assert.AreEqual("1-3-5-6", Braille.Sebut(Braille.Titik('Z'))); Assert.AreEqual("2-4-5-6", Braille.Sebut(Braille.Titik('W')));
        Assert.AreEqual("1-2-3-5", Braille.Sebut(Braille.Titik('R'))); Assert.AreEqual("1-3-4", Braille.Sebut(Braille.Titik('M'))); Assert.AreEqual("1-3-4-5", Braille.Sebut(Braille.Titik('N')));
        Assert.AreEqual("3-4-5-6", Braille.Sebut(Braille.Titik('#'))); Assert.AreEqual(Braille.Titik('B'), Braille.Titik('2')); Assert.AreEqual(Braille.Titik('J'), Braille.Titik('0'));
        Assert.AreEqual(26, Enumerable.Range('A', 26).Select(c => Braille.Titik((char)c)).Distinct().Count());
    }
    [Test] public void RampMengikutiPermen()
    {
        var r = new Ramp { tinggi = 14, panjang = 168, lebar = 95, datar = 120, pegangan = true, kesat = true }; Assert.IsEmpty(r.Periksa("curam lebar datar"));
        r.panjang = 167; CollectionAssert.AreEqual(new[] { "curam" }, r.Periksa("curam lebar")); r.tepi = true; CollectionAssert.Contains(r.Periksa("lebar"), "lebar"); r.lebar = 120; Assert.IsEmpty(r.Periksa("lebar tepi pegangan kesat"));
        Assert.AreEqual(4.8f, new Ramp { tinggi = 1, panjang = 12 }.Derajat, .1f);
    }
 [Test]public void TingkatRampPunyaJawaban(){foreach(var(t,r)in Ramp.Terbatas){bool Ada(int p)=>new Ramp{tinggi=t,panjang=p,lebar=120,tepi=true,kesat=true,pegangan=true,datar=r-p}.Periksa("curam lebar datar tepi kesat pegangan").Count==0;Assert.IsTrue(System.Linq.Enumerable.Range(4,60).Any(k=>Ada(k*10)),$"{t} cm dalam {r} cm");}}
    [Test] public void PerbaikanMembantuBeberapaOrang()
    {
        var m = MedanKampus.Misi3(6); var s = MedanKampus.AwalMisi3(new string[0], true);
        CollectionAssert.AreEqual(new[] { "alex", "sari" }, m.Terbantu("ramp", s)); CollectionAssert.AreEqual(new[] { "alex" }, m.Terbantu("motor", s));
        var (kerja, langkah) = m.Kebutuhan("alex", "FL LB BR RS", s); CollectionAssert.AreEquivalent(new[] { "motor", "portal", "lampu" }, kerja); Assert.AreEqual(3, langkah);
        Assert.AreEqual(5, m.Kebutuhan("alex", "FG GK KR RS", s).langkah);
        CollectionAssert.AreEqual(new[] { Halangan.Undakan, Halangan.Dahan, Halangan.Air }, m.Daftar(m.Cari("KR"), "alex", s, 0, new[] { "alex" }, false).ToArray());
    }
    // Tabel kasus uji PetaAkses di GDD: tokoh, ruas, langkah masuk, perbaikan yang sudah selesai, status yang harus keluar.
    [TestCase("alex", "RS", 0, "", Status.Layak)] [TestCase("luna", "RS", 0, "", Status.Layak)]
    [TestCase("alex", "GR", 0, "", Status.TidakLayak)] [TestCase("luna", "GR", 0, "", Status.Informasi)]
    [TestCase("alex", "FL", 0, "", Status.TidakLayak)] [TestCase("alex", "FL", 0, "motor", Status.Pendamping)] [TestCase("alex", "FL", 0, "motor,lampu", Status.Layak)]
    [TestCase("luna", "FL", 0, "", Status.Layak)] [TestCase("luna", "FL", 0, "motor", Status.Informasi)]
    [TestCase("alex", "GK", 0, "", Status.Informasi)] [TestCase("alex", "GK", 6, "", Status.TidakLayak)] [TestCase("luna", "GK", 0, "", Status.Informasi)] [TestCase("luna", "GK", 6, "", Status.TidakLayak)]
    [TestCase("alex", "BR", 0, "", Status.Layak)] [TestCase("luna", "BR", 0, "", Status.Pendamping)]
    [TestCase("sari", "KR", 0, "ramp,dahan", Status.TidakLayak)] [TestCase("sari", "KR", 0, "ramp,dahan,selokan", Status.Informasi)]
    public void StatusRuasPerTokohDanFase(string n, string ruas, int t, string sudah, Status mau)
    {
        var m = MedanKampus.Misi3(6); var s = MedanKampus.AwalMisi3(sudah.Split(',').Where(x => x != ""), true); Assert.AreEqual(mau, m.Nilai(m.Cari(ruas), n, s, t).status);
    }
    [Test] public void StatusTidakMencampurKeselamatanDenganAkses()
    {
        var m = MedanKampus.Misi3(6); var v = m.Nilai(m.Cari("KR"), "alex", MedanKampus.AwalMisi3(new string[0], true), 0);
        CollectionAssert.AreEqual(new[] { Halangan.Dahan, Halangan.Air }, v.keselamatan); CollectionAssert.AreEqual(new[] { Halangan.Undakan }, v.akses); Assert.IsFalse(v.cukupDikawal); Assert.AreEqual(1, v.langkah);
    }
    [Test] public void RuasDiperiksaSampaiLangkahTerakhir()
    {
        // Jalur Bundaran makan 2 langkah. Masuk di langkah 11 berarti selesai di fase 4 ketika airnya 25 cm, jadi ditolak sejak awal.
        var m = MedanKampus.Misi3(6); var s = MedanKampus.AwalMisi3(new string[0], true); Assert.AreEqual(5, m.Air(m.Cari("BR"), s, m.Fase(11)));
        Assert.AreEqual(Halangan.Tidak, m.Periksa(m.Cari("BR"), "mika", s, 10, new[] { "mika" }, false)); Assert.AreEqual(Halangan.Air, m.Periksa(m.Cari("BR"), "mika", s, 11, new[] { "mika" }, false));
    }
    [Test] public void RuteYangSudahSahTidakDibatalkanPerbaikan()
    {
        // Air hanya naik sesuai jadwal dan perbaikan hanya mengurangi hambatan, jadi orang yang sudah berangkat tidak pernah terjebak.
        var m = MedanKampus.Misi3(6); var semua = m.biaya.Keys.ToArray();
        for (int b = 0; b < 1 << semua.Length; b++) for (int t = 0; t < m.batas; t++)
        {
            var s = MedanKampus.AwalMisi3(semua.Where((_, i) => (b >> i & 1) == 1), true); s.t = t;
            foreach (var n in s.letak.Keys) if (m.Mandiri(n, s) is { } r) foreach (var a in semua) { var z = s.Salin(); z.sudah.Add(a); int q = t; foreach (var x in r.ruas) { Assert.AreEqual(Halangan.Tidak, m.Periksa(x, n, z, q, new[] { n }, false), $"{n} {x.kode} {a}"); q += x.langkah; } }
        }
    }
    [Test] public void BuSariLelahSetelahBerjalan()
    {
        var m = MedanKampus.Misi3(6); var s = MedanKampus.AwalMisi3(new[] { "ramp", "dahan", "selokan" }, true); Assert.IsNotNull(m.Mandiri("sari", s));
        m.Pindahkan("sari", m.Cari("GK"), s); m.Pindahkan("sari", m.Cari("GK"), s); Assert.AreEqual("K", s.letak["sari"]); Assert.IsNull(m.Mandiri("sari", s));
    }
    [Test] public void DelapanArahSuaraBisaDibedakan()
    {
        Assert.AreEqual(8, Enumerable.Range(0, 8).Select(i => ((int)System.Math.Round(Telinga.Kiri(i) * 20), (int)System.Math.Round(Telinga.Jernih(i) * 20))).Distinct().Count());
        Assert.Greater(Telinga.Kanan(2), Telinga.Kiri(2)); Assert.Greater(Telinga.Jernih(0), Telinga.Jernih(4)); Assert.AreEqual(6, Telinga.Relatif(0, 2)); StringAssert.Contains("kanan", Telinga.Petunjuk(6, 2));
    }
    [Test] public void RuteMaketTerpendekBelumTentuBisaDilalui()
    {
        PetaMaket k = PetaMaket.Kampus(false), h = PetaMaket.Kampus(true); Assert.AreEqual(215, k.TerpendekDiKertas()); Assert.AreEqual(285, k.Terbaik(Penempuh.Alex)); Assert.AreEqual(315, h.Terbaik(Penempuh.Alex)); Assert.AreEqual(215, k.Terbaik(Penempuh.Sari));
    }
    [Test] public void BangkuSinggahPunyaTepatSatuJawaban()
    {
        foreach (var hujan in new[] { false, true })
        {
            var benar = new System.Collections.Generic.List<string>(); int n = Singgah.Semua.Length;
            for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) if (Singgah.Uji(new[] { a, b, c }, hujan).sebab == null) benar.Add($"{a}{b}{c}");
            Assert.AreEqual(hujan ? "146" : "135", string.Join(",", benar));
        }
        Assert.AreEqual((100, "jauh", -1), Singgah.Uji(new int[0], false)); Assert.AreEqual((130, "buruk", 2), Singgah.Uji(new[] { 0, 2, 5 }, false));
    }
    [Test] public void AlatTandaHarusLolosSemuaKeadaan()
    {
        var a = new AlatTanda { lampu = 1, letak = 0, pesan = 1, daya = 1 }; Assert.IsTrue(AlatTanda.Keadaan.All(k => a.Gagal(k) == null)); int lolos = 0;
        for (int l = 0; l < 3; l++) for (int t = 0; t < 2; t++) for (int p = 0; p < 3; p++) for (int d = 0; d < 2; d++) if (AlatTanda.Keadaan.All(k => new AlatTanda { lampu = l, letak = t, pesan = p, daya = d }.Gagal(k) == null)) lolos++;
        Assert.AreEqual(1, lolos);
    }
    [Test] public void KesanMenyebutPilihanPemain()
    {
        Jejak J(string dulu, int coba) => new Jejak { judul = "x", dulu = dulu, jadi = "y", coba = coba };
        Assert.IsNull(Kesan.Terberat(new[] { J(null, 1) })); Assert.AreEqual("b", Kesan.Terberat(new[] { J("a", 2), J("b", 4), J(null, 1) }).dulu);
        Assert.AreEqual("\"bangku di tengah\"", Kesan.Kutip(" \"bangku di tengah\". ")); StringAssert.Contains("\"bangku di tengah\"", Kesan.Tuan("sari", 70, 70, new[] { J("bangku di tengah", 2) }));
        foreach (var t in new[] { "luna", "mika", "alex", "raka", "sari" }) Assert.AreNotEqual(Kesan.Tuan(t, 95, 70, new[] { J(null, 1) }), Kesan.Tuan(t, 40, 70, new[] { J("a", 3) }));
    }
    [Test] public void NilaiLabDihitung() { Assert.AreEqual(73, new NilaiLab { paham = 100, terap = 70, putus = 50 }.Rata); Assert.AreEqual(85, NilaiLab.Rerata(new[] { NilaiLab.Coba(1), NilaiLab.Coba(2) })); Assert.AreEqual(30, NilaiLab.Coba(9)); }
}
