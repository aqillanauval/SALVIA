using System;using System.Runtime.InteropServices;using UnityEngine;
namespace RWB{
/// Benda yang diulang ribuan kali (pohon, motor, jendela), dikelompokkan per petak 150 m.
public class DataSalinan:ScriptableObject{
 [Serializable,StructLayout(LayoutKind.Sequential)]public struct Butir{public Vector3 p;public float a;public Vector3 s;public uint w;}
 [Serializable]public struct Petak{public int jenis,mulai,n;public Bounds batas;}
 [Serializable]public class Jenis{public string nama;public Mesh[] bentuk;public Material[] bahan;public int[] mulaiBahan;public bool bayang;public float[] batas;}
 public Jenis[] jenis;public Petak[] petak;[HideInInspector]public Butir[] butir;/** Bersihkan butir yang menghalangi jalur misi. */public bool jalur=true;}
}
