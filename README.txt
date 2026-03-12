
MHXX RNG Android APK Project

Build steps (Linux / WSL / Ubuntu):

1. install dependencies
pip install buildozer
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip

2. build apk
buildozer -v android debug

APK will appear in:
bin/mhxxrng-debug.apk
