import os
import shutil

root = r"c:\Users\arielitu\Desktop\stitch_sonrisa_premium_dental_clinic (1)\stitch_sonrisa_premium_dental_clinic"
folders_to_remove = [
    "landing_page_cl_nica_dental_elite",
    "landing_page_mejorada_cl_nica_dental_elite_1",
    "clinical_excellence",
    "high_end_modern_dental_clinic_interior._bright_clean_minimalist_architectural",
]

for folder in folders_to_remove:
    target = os.path.join(root, folder)
    if os.path.exists(target):
        shutil.rmtree(target)
        print(f"Removed: {folder}")
    else:
        print(f"Not found: {folder}")

print("Remaining root entries:")
for entry in sorted(os.listdir(root)):
    print(entry)
