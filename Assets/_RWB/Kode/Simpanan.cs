using System;using System.Collections.Generic;using System.IO;using UnityEngine;
namespace RWB{
[Serializable]public class Setelan{public float utama=.9f,musik=.55f,efek=.85f,teks=1,mouse=1,lajuPanah=1,guncangan=1;/** Melihat sekeliling: 0 mouse dan tombol panah, 1 tombol panah saja, 2 mouse saja (panah untuk berjalan). */public int lihat;public bool pembuka,kameraIkut=true,kurangiGerak,modeTenang,tekanSekali,petaKecil=true,latarSubtitle=true,santai,balikY,kontras,ringkas,peringatanIsi=true,awal;public int mutu=1;public string tombol="";}
[Serializable]public class Nilai1{public int misi,k,a,c,d;}
[Serializable]public class Simpanan{public int misi,terbuka;public bool mulai,kanalTeks;public List<string> perbaikan=new(),catatan=new(),profil=new(),alat=new();/** Lembar pengamatan isyarat yang ditulis pemain dari video glosarium. */public List<string> isyarat=new();public List<Nilai1> nilai=new();public List<Aturan.NilaiLab> lab=new();public int tesAwal=-1,tesAkhir=-1,salahAwal,salahAkhir,skenario=-1;
 public static bool Uji; // percobaan dari Editor tidak menyentuh simpanan pemain
 static string Jalur(string n)=>Path.Combine(Application.persistentDataPath,(Uji||Antarmuka.Otomatis!=null?"uji_":"")+n);
 /// Nama permainan pernah berganti, jadi folder datanya ikut pindah. Simpanan lama disalin sekali.
 static void Pindahkan(string n){var lama=Path.Combine(Application.persistentDataPath,"../../Tim Rescue Without Barriers/Rescue Without Barriers",n);if(!File.Exists(Jalur(n))&&Jalur(n).EndsWith(Path.DirectorySeparatorChar+n)&&File.Exists(lama))File.Copy(lama,Jalur(n));}
 static T Baca<T>(string n)where T:new(){try{Pindahkan(n);if(File.Exists(Jalur(n)))return JsonUtility.FromJson<T>(File.ReadAllText(Jalur(n)))??new();}catch(Exception e){Debug.LogWarning("Simpanan tidak terbaca, berkas lama disisihkan: "+e.Message);File.Copy(Jalur(n),Jalur(n+".rusak"),true);}return new();}
 static void Tulis(string n,object o){try{var t=Jalur(n+".baru");File.WriteAllText(t,JsonUtility.ToJson(o,true));File.Copy(t,Jalur(n),true);File.Delete(t);}catch(Exception e){Debug.LogError("Gagal menyimpan: "+e.Message);}}
 public static Simpanan Muat()=>Baca<Simpanan>("simpanan.json");public void Simpan()=>Tulis("simpanan.json",this);
 public static Setelan MuatSetelan()=>Baca<Setelan>("setelan.json");public static void Simpan(Setelan s)=>Tulis("setelan.json",s);
 public void Catat(string s){if(!catatan.Contains(s))catatan.Add(s);}public bool Kenal(string id)=>profil.Contains(id);
 public Aturan.NilaiLab Lab(string id)=>lab.Find(x=>x.id==id);/** Mini-game ini sudah lulus. */public bool Bintang(string id)=>Lab(id)is{}n&&n.Rata>=DataMini.Target;/** Lencana seorang tuan rumah. */public bool Lencana(string tokoh)=>System.Array.TrueForAll(DataLencana.Cari(tokoh).syarat,Bintang);
 public int JumlahBintang(string tokoh=null){int n=0;foreach(var d in DataMini.Semua)if((tokoh==null||d.tokoh==tokoh)&&Bintang(d.id))n++;return n;}
 /// Hanya hasil terbaik yang disimpan.
 public void SetLab(Aturan.NilaiLab n){if(Lab(n.id)is{}l&&l.Rata>=n.Rata)return;lab.RemoveAll(x=>x.id==n.id);lab.Add(n);}
 public void SetNilai(Nilai1 n){nilai.RemoveAll(x=>x.misi==n.misi);nilai.Add(n);}}
}
