#!/bin/bash
# A robust script to set up the project environment for Ubuntu 24.04 (Noble Numbat).
# This script manually installs a comprehensive list of dependencies and browsers.
# The syntax error from the previous version has been fixed.
set -e

echo "--- Starting Project Setup ---"
echo ""

# Step 1: Install Python packages
echo "[STEP 1/4] Installing Python packages..."
pip install -r requirements.txt
echo "--> Python packages installed."
echo ""

# Step 2: Update package lists
echo "[STEP 2/4] Updating package manager lists..."
sudo apt-get update
echo "--> Package lists updated."
echo ""

# Step 3: Install ALL system dependencies with corrected syntax
echo "[STEP 3/4] Installing system dependencies..."
sudo apt-get install -y \
    libasound2t64 \
    libatk-bridge2.0-0t64 \
    libatk1.0-0t64 \
    libatspi2.0-0t64 \
    libcairo-gobject2 \
    libcairo2 \
    libcups2t64 \
    libdbus-1-3 \
    libdrm2 \
    libgbm1 \
    libglib2.0-0t64 \
    libgtk-3-0t64 \
    libnspr4 \
    libnss3 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libx11-6 \
    libx11-xcb1 \
    libxcb1 \
    libxcomposite1 \
    libxcursor1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxi6 \
    libxrandr2 \
    libxrender1 \
    libxss1 \
    libxtst6 \
    libgdk-pixbuf-2.0-0 \
    libgstreamer1.0-0 \
    gstreamer1.0-plugins-base \
    gstreamer1.0-plugins-good \
    gstreamer1.0-plugins-bad \
    gstreamer1.0-libav \
    libvpx9 \
    libwebpdemux2 \
    libwoff1 \
    libopus0 \
    libharfbuzz-icu0 \
    libenchant-2-2 \
    libhyphen0 \
    libflite1 \
    libgles2 \
    libegl1 \
    libnotify4 \
    libsecret-1-0 \
    libxkbcommon0 \
    xvfb
echo "--> System dependencies installed."
echo ""

# Step 4: Install Playwright browsers
echo "[STEP 4/4] Installing Playwright browsers..."
python -m playwright install
echo "--> Playwright browsers installed."
echo ""

echo "--- ✅ SETUP COMPLETE! ---"
echo "Run the project with: python auto_restart_parallel.py"
