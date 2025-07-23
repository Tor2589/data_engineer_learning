



pip check
IF %ERRORLEVEL% NEQ 0 exit /B 1
pytest -v --ignore=tests/test_handlers.py
IF %ERRORLEVEL% NEQ 0 exit /B 1
exit /B 0
