#!/bin/bash
# bl.sh skrip.py argumen…  → jalankan skrip di Blender tanpa jendela, tampilkan hanya yang penting
cd "$(dirname "$0")"; s=$1; shift; ${UTAS:+nice -n 19 }"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b ${UTAS:+-t $UTAS} --factory-startup --python-expr "import sys; sys.path.insert(0, r'$(cygpath -w .)')" -P "$s" -- "$@" 2>&1 | grep -vE "^Fra:|^$|Sample|Saved|Time:|^Blender|quit"
