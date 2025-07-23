$Env:CONDA_EXE = "D:/SagarDE/data_engineer_learning/Anaconda\Scripts\conda.exe"
$Env:_CE_M = $null
$Env:_CE_CONDA = $null
$Env:_CONDA_ROOT = "D:/SagarDE/data_engineer_learning/Anaconda"
$Env:_CONDA_EXE = "D:/SagarDE/data_engineer_learning/Anaconda\Scripts\conda.exe"
$CondaModuleArgs = @{ChangePs1 = $True}
Import-Module "$Env:_CONDA_ROOT\shell\condabin\Conda.psm1" -ArgumentList $CondaModuleArgs

Remove-Variable CondaModuleArgs