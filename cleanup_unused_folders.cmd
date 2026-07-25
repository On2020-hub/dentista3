@echo off
set ROOT=%~dp0
setlocal enabledelayedexpansion
for %%D in (
  "landing_page_cl_nica_dental_elite"
  "landing_page_mejorada_cl_nica_dental_elite_1"
  "clinical_excellence"
  "high_end_modern_dental_clinic_interior._bright_clean_minimalist_architectural"
  "cleanup_unused_folders.py"
) do (
  if exist "%ROOT%%%~D" (
    if exist "%ROOT%%%~D\" (
      rmdir /s /q "%ROOT%%%~D"
    ) else (
      del /f /q "%ROOT%%%~D"
    )
  )
)
dir /b "%ROOT%"
