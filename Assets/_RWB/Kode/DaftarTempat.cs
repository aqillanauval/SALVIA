using System;using UnityEngine;
namespace RWB{public class DaftarTempat:ScriptableObject{[Serializable]public struct Titik{public string nama;public Vector3 letak;public float tinggi,arah;public int lantai;}public Titik[] gedung,papan;}}
