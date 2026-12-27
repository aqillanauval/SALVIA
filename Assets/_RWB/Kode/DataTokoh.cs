using System;using UnityEngine;
namespace RWB{
/// Pose dan sifat badan satu tokoh, berasal dari lembar karakter.
public class DataTokoh:ScriptableObject{
 [Serializable]public class Pose{public string nama,judul;public float y;public float[] q;public string ki,ka,alatKi,alatKa;
  public Quaternion Q(int i)=>new(q[i*4],q[i*4+1],q[i*4+2],q[i*4+3]);}
 public string id,nama;public float tinggi=1;public bool kursi,jalan;public Pose[] pose;}
}
