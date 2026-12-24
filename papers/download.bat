@echo off
setlocal
cd /d "%~dp0"
set "BASE=https://pmt.physicsandmathstutor.com/download/Physics/A-level/Past-Papers/AQA"
set /a OK=0
set /a BAD=0
echo Saving 81 PDFs into: %CD%
echo.
for %%T in (QP MS) do (
  for %%Y in (2017 2018 2019 2020 2021 2022 2023 2024 2025) do (
    call :june "Paper-1" "Paper 1" %%Y %%T
    call :june "Paper-2" "Paper 2" %%Y %%T
    call :june "Paper-3A" "Paper 3A" %%Y %%T
    call :june "Paper-3B-A" "Paper 3B Astrophysics" %%Y %%T
  )
  call :spec "Paper-1" "Paper 1" %%T
  call :spec "Paper-2" "Paper 2" %%T
  call :spec "Paper-3A" "Paper 3A" %%T
  call :spec "Paper-3B-A" "Paper 3B Astrophysics" %%T
)
set "URL=%BASE%/Data%%20Sheet.pdf"
set "OUT=AQA Physics Data Sheet.pdf"
call :fetch
echo.
echo Finished. Saved or already there: %OK%   Failed: %BAD%
pause
exit /b

:june
set "URL=%BASE%/%~1/%~4/June%%20%~3%%20%~4.pdf"
set "OUT=AQA Physics %~2 June %~3 %~4.pdf"
goto fetch

:spec
set "URL=%BASE%/%~1/%~3/Specimen%%20%~3.pdf"
set "OUT=AQA Physics %~2 Specimen %~3.pdf"
goto fetch

:fetch
if exist "%OUT%" (
  echo Already there: %OUT%
  set /a OK+=1
  exit /b
)
curl.exe -fsSL --retry 2 -o "%OUT%.part" "%URL%"
if errorlevel 1 goto failed
findstr /m /c:"%%PDF-" "%OUT%.part" >nul
if errorlevel 1 goto failed
move /y "%OUT%.part" "%OUT%" >nul
echo Saved: %OUT%
set /a OK+=1
timeout /t 1 /nobreak >nul
exit /b

:failed
if exist "%OUT%.part" del "%OUT%.part"
echo FAILED: %OUT%
set /a BAD+=1
exit /b