



pip check
IF %ERRORLEVEL% NEQ 0 exit /B 1
pytest -v -k "not (test_get_default_config or test_get_config_with_production_environment or test_cloud_development or test_cloud_production or test_default_env)" --ignore=tests/test_backend_proxy.py --ignore=tests/test_handler.py
IF %ERRORLEVEL% NEQ 0 exit /B 1
exit /B 0
