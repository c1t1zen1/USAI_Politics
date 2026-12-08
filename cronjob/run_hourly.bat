@echo off
REM USAIPOLITICS.COM — Autonomous Hourly Runner (Windows Server / Task Scheduler)
REM Run every hour without interactive terminal
cd /d "%~dp0\.."
echo [%DATE% %TIME%] Running USAIPOLITICS.COM autonomous cycle...
python cronjob\usaipolitics_engine.py --run-once
echo [%DATE% %TIME%] Cycle finished.
