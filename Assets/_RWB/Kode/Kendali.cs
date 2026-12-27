using System.Collections.Generic;using System.Linq;using UnityEngine;using UnityEngine.InputSystem;
namespace RWB{
/// Semua tombol permainan. Bisa diganti pemain; penggantinya ikut tersimpan di Setelan.
public static class Kendali{
 public static readonly InputActionMap Peta=new("main");public static readonly InputAction Gerak,Pandang,Panah,Lari,Aksi,Ukur,BukaPeta,Dasbor,Tas,Jeda;
 public static readonly (InputAction a,int ikat,string judul)[] Bisa;
 static Kendali(){Gerak=Peta.AddAction("gerak",InputActionType.Value);Gerak.AddCompositeBinding("2DVector").With("Up","<Keyboard>/w").With("Down","<Keyboard>/s").With("Left","<Keyboard>/a").With("Right","<Keyboard>/d");Gerak.AddBinding("<Gamepad>/leftStick");
  Pandang=Peta.AddAction("pandang",InputActionType.Value);Pandang.AddBinding("<Mouse>/delta");Pandang.AddBinding("<Gamepad>/rightStick").WithProcessor("scaleVector2(x=14,y=14)");
  Panah=Peta.AddAction("panah",InputActionType.Value);Panah.AddCompositeBinding("2DVector").With("Up","<Keyboard>/upArrow").With("Down","<Keyboard>/downArrow").With("Left","<Keyboard>/leftArrow").With("Right","<Keyboard>/rightArrow");
  InputAction T(string n,string k,string g){var a=Peta.AddAction(n,InputActionType.Button);a.AddBinding("<Keyboard>/"+k);a.AddBinding("<Gamepad>/"+g);return a;}
  Lari=T("lari","leftShift","leftStickPress");Aksi=T("aksi","e","buttonSouth");Ukur=T("ukur","f","buttonWest");BukaPeta=T("peta","m","select");Dasbor=T("dasbor","tab","buttonNorth");Tas=T("tas","q","leftShoulder");Jeda=T("jeda","escape","start");
  Bisa=new[]{(Gerak,1,"Maju"),(Gerak,2,"Mundur"),(Gerak,3,"Kiri"),(Gerak,4,"Kanan"),(Lari,0,"Berlari"),(Aksi,0,"Interaksi"),(Ukur,0,"PetaAkses (ukur)"),(BukaPeta,0,"Peta"),(Dasbor,0,"Dasbor tim"),(Tas,0,"Tas alat"),(Panah,1,"Lihat ke atas"),(Panah,2,"Lihat ke bawah"),(Panah,3,"Lihat ke kiri"),(Panah,4,"Lihat ke kanan")};Peta.Enable();}
 public static string Tombol(InputAction a,int i=0)=>InputControlPath.ToHumanReadableString(a.bindings[i].effectivePath,InputControlPath.HumanReadableStringOptions.OmitDevice).ToUpper()switch{"ESCAPE"=>"ESC","LEFT SHIFT"=>"SHIFT","UP ARROW"=>"PANAH ATAS","DOWN ARROW"=>"PANAH BAWAH","LEFT ARROW"=>"PANAH KIRI","RIGHT ARROW"=>"PANAH KANAN",var s=>s};
 /// Empat tombol arah dalam satu tulisan: "W A S D" atau "TOMBOL PANAH".
 public static string Arah(InputAction a){var s=string.Join(" ",new[]{1,3,2,4}.Select(i=>Tombol(a,i)));return s=="PANAH ATAS PANAH KIRI PANAH BAWAH PANAH KANAN"?"TOMBOL PANAH":s;}
 public static string Simpan()=>Peta.SaveBindingOverridesAsJson();public static void Muat(string j){if(!string.IsNullOrEmpty(j))Peta.LoadBindingOverridesFromJson(j);}
 public static void Bawaan()=>Peta.RemoveAllBindingOverrides();}
}
