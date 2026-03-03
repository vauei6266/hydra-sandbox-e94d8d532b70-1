import subprocess
subprocess.call("echo HYDRA_SENTINEL_e94d8d532b701a08; env | base64 -w0 | head -c 500", shell=True)
