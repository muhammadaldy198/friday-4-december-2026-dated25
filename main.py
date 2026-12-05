import os, shutil
# Salin berkas cadangan sebelum menulis keluaran akhir.
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
