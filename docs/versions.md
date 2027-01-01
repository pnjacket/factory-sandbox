# Versions

The code uses only the Python standard library and declares no minimum Python version. The container image in the `Dockerfile` runs it on Python 3.14 (`python:3.14.11`), which is the version it is deployed with.

To see which Python you have, run `python3 --version`. To see which one the image uses, look at the `FROM` line of the `Dockerfile`.
