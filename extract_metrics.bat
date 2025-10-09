@echo off
set RESULTS_DIR=results
set OUTDIR=analysis

echo Creating output directory...
if not exist "%OUTDIR%" mkdir "%OUTDIR%"

for %%S in (1 2 3 4 5) do (
    set SCEN_DIR=%RESULTS_DIR%\scenario%%S
    echo Processing Scenario %%S...

    if exist "%RESULTS_DIR%\scenario%%S" (
        if exist "%RESULTS_DIR%\scenario%%S\*.vec" (
            for %%F in ("%RESULTS_DIR%\scenario%%S\*.vec") do (
                echo Exporting vector data from %%F...
                scavetool export -T vector -F csv -o "%OUTDIR%\scenario%%S\vectors.csv" "%%F"
            )
        ) else (
            echo No .vec file found in Scenario %%S
        )

        if exist "%RESULTS_DIR%\scenario%%S\*.sca" (
            for %%F in ("%RESULTS_DIR%\scenario%%S\*.sca") do (
                echo Exporting scalar data from %%F...
                scavetool export -T scalar -F csv -o "%OUTDIR%\scenario%%S\scalars.csv" "%%F"
            )
        ) else (
            echo No .sca file found in Scenario %%S
        )
    ) else (
        echo Scenario %%S folder not found!
    )
)

echo Export complete! All CSV files saved in "%OUTDIR%" folder.
pause
