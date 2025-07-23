



pip check
IF %ERRORLEVEL% NEQ 0 exit /B 1
set JUPYTER_PLATFORM_DIRS=1
IF %ERRORLEVEL% NEQ 0 exit /B 1
jupyter --paths
IF %ERRORLEVEL% NEQ 0 exit /B 1
cd ./backend_lib/project_filebrowser/
IF %ERRORLEVEL% NEQ 0 exit /B 1
exit /B 0
