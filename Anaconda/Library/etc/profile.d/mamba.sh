export MAMBA_ROOT_PREFIX="D:/SagarDE/data_engineer_learning/Anaconda/Library"
__mamba_setup="$("D:/SagarDE/data_engineer_learning/Anaconda/Library/bin/mamba" shell hook --shell posix 2> /dev/null)"
if [ $? -eq 0 ]; then
    eval "$__mamba_setup"
else
    alias mamba="D:/SagarDE/data_engineer_learning/Anaconda/Library/bin/mamba"  # Fallback on help from mamba activate
fi
unset __mamba_setup
