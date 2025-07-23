



pip check
IF %ERRORLEVEL% NEQ 0 exit /B 1
if not exist %PREFIX%\Scripts\.nb_conda_kernels-post-link.bat (exit 1)
IF %ERRORLEVEL% NEQ 0 exit /B 1
if not exist %PREFIX%\Scripts\.nb_conda_kernels-pre-unlink.bat (exit 1)
IF %ERRORLEVEL% NEQ 0 exit /B 1
python -m nb_conda_kernels list
IF %ERRORLEVEL% NEQ 0 exit /B 1
set JUPYTER_PLATFORM_DIRS=1
IF %ERRORLEVEL% NEQ 0 exit /B 1
jupyter --paths
IF %ERRORLEVEL% NEQ 0 exit /B 1
python -m pytest -v -m "not testbed" tests --disable-pytest-warnings
IF %ERRORLEVEL% NEQ 0 exit /B 1
exit /B 0
