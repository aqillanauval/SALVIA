cd /c/Users/aqill/UnityProjects/RescueWithoutBarriers/Alat/blender
for f in gedung_f samantha rumah; do UTAS=9 bash bl.sh $f.py bake 48 2>&1 | grep -E "cahaya |uv |titik|Error|line " | cut -c1-200; echo "$f selesai $(date +%H:%M)"; done
