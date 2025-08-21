# ![Icon](https://raw.githubusercontent.com/mathoudebine/turing-smart-screen-python/main/res/icons/monitor-icon-17865/24.png) turing-smart-screen-python-nas

## 🚀 Enhanced Fork with Synology NAS Monitoring

This is a **fork** of the original [turing-smart-screen-python](https://github.com/mathoudebine/turing-smart-screen-python) project by [@mathoudebine](https://github.com/mathoudebine), enhanced with **Synology NAS monitoring capabilities**.

### ✨ **New Features Added:**
- **🖥️ Synology NAS Monitoring** - Real-time CPU, RAM, Storage, Temperature, and Drive Health monitoring
- **🔐 Secure Credential Management** - User-friendly configuration via `config.yaml`
- **📊 Enhanced Display Metrics** - Additional system information beyond standard hardware monitoring
- **🔄 Robust Connection Handling** - Retry logic and timeout management for reliable NAS connectivity

### 📚 **Original Project:**
- **Base Project**: [mathoudebine/turing-smart-screen-python](https://github.com/mathoudebine/turing-smart-screen-python)
- **License**: GPL-3.0 (allows modifications and derivative works)
- **Original Author**: [@mathoudebine](https://github.com/mathoudebine)

### ⚠️ DISCLAIMER - PLEASE READ ⚠️

This project is **not affiliated, associated, authorized, endorsed by, or in any way officially connected with Turing / XuanFang / Kipye brands**, or any of theirs subsidiaries, affiliates, manufacturers or sellers of their products. All product and company names are the registered trademarks of their original owners.

This project is an open-source alternative software, NOT the original software provided for the smart screens. **Please do not open issues for USBMonitor.exe/ExtendScreen.exe or for the smart screens hardware here**.
* for Turing Smart Screen, use the official forum here: http://discuz.turzx.com/
* for other smart screens, contact your reseller
---

![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black) ![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logoColor=white&logo=data:image/svg%2bxml;base64,PHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU+V2luZG93czwvdGl0bGU+PHBhdGggZmlsbCA9ICIjRkZGRkZGIiBkPSJNMCwwSDExLjM3N1YxMS4zNzJIMFpNMTIuNjIzLDBIMjRWMTEuMzcySDEyLjYyM1pNMCwxMi42MjNIMTEuMzc3VjI0SDBabTEyLjYyMywwSDI0VjI0SDEyLjYyMyIvPjwvc3ZnPg==) [![macOS](https://img.shields.io/badge/mac%20os%20(⚠️major%20bug)-000000?style=for-the-badge&logo=apple&logoColor=white)](https://github.com/mathoudebine/turing-smart-screen-python/issues/7) ![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-A22846?style=for-the-badge&logo=Raspberry%20Pi&logoColor=white) ![Python](https://img.shields.io/badge/Python-3.9/3.13-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54) [![Licence](https://img.shields.io/github/license/mathoudebine/turing-smart-screen-python?style=for-the-badge)](./LICENSE)
  
A Python system monitor program and an abstraction library for **small IPS USB-C (UART) displays**, enhanced with **Synology NAS monitoring capabilities**.    

**Supported operating systems**: macOS, Windows, Linux (incl. Raspberry Pi), basically all OS that support Python 3.9+

## How to start

### [> Follow instructions on the wiki to configure and start this project.](https://github.com/mathoudebine/turing-smart-screen-python/wiki)

### 🔐 Configuration (User-Friendly)

The easiest way to configure your NAS credentials and API keys is to edit the `config.yaml` file directly. Simply replace the placeholder values with your actual credentials:

```yaml
# NAS Configuration
NAS_HOST: http://your-nas-ip:5000
NAS_USERNAME: your-username
NAS_PASSWORD: your-secure-password
```

**Alternative: Environment Variables**
You can also use environment variables by creating a `.env` file, but editing `config.yaml` is simpler for most users.

**Important:**
- The system automatically detects and uses your credentials from `config.yaml`
- Environment variables are still supported as a fallback option

## 🚀 **How to Use NAS Monitoring**

### **Step 1: Get Your Synology NAS Credentials**

#### **Option A: Admin User (Recommended)**
1. **Log into your Synology DSM** web interface (usually `http://your-nas-ip:5000`)
2. **Go to Control Panel → User & Group**
3. **Create a new user** or use an existing admin account
4. **Ensure the user has these permissions**:
   - ✅ **File Station** access
   - ✅ **System Information** access
   - ✅ **Storage Manager** access

#### **Option B: Limited User (Basic Monitoring)**
1. **Create a limited user** with restricted permissions
2. **Grant access to**:
   - ✅ **File Station** (for storage information)
   - ❌ **System Information** (will show "N/A" for CPU/RAM)

### **Step 2: Configure Your Credentials**

#### **Method 1: Edit config.yaml (Easiest)**
1. **Open** `config.yaml` in any text editor
2. **Find the NAS section** and replace the placeholder values:

```yaml
# Synology NAS monitoring configuration
# Replace these placeholder values with your actual NAS credentials
NAS_HOST: http://your-nas-ip:5000   # Your NAS IP address
NAS_USERNAME: your-username         # Your NAS username
NAS_PASSWORD: your-actual-password  # Your NAS password
NAS_ENABLED: true
```

3. **Save the file** and restart the program

#### **Method 2: Environment Variables**
1. **Copy** `env.example` to `.env`
2. **Fill in your credentials**:

```bash
NAS_HOST=http://your-nas-ip:5000
NAS_USERNAME=your-username
NAS_PASSWORD=your-actual-password
```

### **Step 3: Test Your Connection**

1. **Run the program**: `python main.py`
2. **Check the logs** for connection status
3. **Look for these success messages**:
   - ✅ "Login successful with session: Core"
   - ✅ "Creating NAS monitor for http://your-nas-ip:5000"

### **Step 4: Customize Your Display**

The **NASDisplay theme** is automatically set as the default theme and is fully configured for NAS monitoring. You can customize:

- **Update intervals** (default: 15 minutes)
- **Display layout** (CPU, RAM, Storage, Temperature, Health)
- **Font sizes and colors**
- **Positioning** of each metric

### **🔧 Troubleshooting Common Issues**

#### **Connection Timeout**
- **Check NAS accessibility**: Try opening `http://your-nas-ip:5000` in a browser
- **Verify credentials**: Ensure username/password are correct
- **Check permissions**: User needs File Station access at minimum

#### **"N/A" Values Displayed**
- **Admin access required** for CPU/RAM monitoring
- **Limited users** will see "N/A (Limited Access)" for system metrics
- **Storage information** works for all user types

#### **Program Hangs**
- **Increase timeout values** in `synology_monitor.py` if needed
- **Check NAS load** - heavy uploads/downloads can cause timeouts
- **Verify network stability** between your computer and NAS

### **📱 What You'll See on Your Display**

With the NASDisplay theme, you'll get:

```
CPU: 5.2%            ← Real-time CPU usage
RAM: 67.8%           ← Memory utilization
Storage: 78.3%       ← Overall storage usage
3521GB / 7324GB      ← Used/Total storage
Health: 2/2 OK       ← Drive health status
Temp: 32°C/34°C      ← Disk temperatures
```
## System monitor

This project is mainly a complete standalone program to use your screen as a system monitor, like the original vendor app.  
Some themes are already included for a quick start!  

### 🖥️ **NAS Monitoring Features (New!)**

This fork extends the original project with comprehensive **Synology NAS monitoring**:

- **📊 Real-time Metrics**: CPU usage, RAM usage, Storage utilization, Disk temperatures, Drive health status
- **🔐 Secure Authentication**: Support for both admin and limited-access NAS users
- **⚡ Smart Caching**: Efficient data retrieval with configurable update intervals
- **🔄 Robust Connectivity**: Automatic retry logic and timeout management
- **🎨 Custom Themes**: NASDisplay theme included with optimized layout and positioning
- **🛡️ Error Handling**: Graceful fallbacks and informative error messages

### [> Configure and start system monitor](https://github.com/mathoudebine/turing-smart-screen-python/wiki/System-monitor-:-how-to-start)
<img src="res/docs/config_wizard.png"/>  

* Fully functional multi-OS code base (operates out of the box, tested on Windows, Linux & MacOS).
* Display configuration using GUI configuration wizard or `config.yaml` file: no Python code to edit.
* Compatible with [3.5" & 5" smart screen models (Turing, XuanFang...)](https://github.com/mathoudebine/turing-smart-screen-python/wiki/Hardware-revisions). Backplate RGB LEDs are also supported for available models!
* Support [multiple hardware sensors and metrics (CPU/GPU usage, temperatures, memory, disks, etc)](https://github.com/mathoudebine/turing-smart-screen-python/wiki/System-monitor-:-themes#stats-entry) with configurable refresh intervals.
* Allow [creation of themes (see `res/themes`) with `theme.yaml` files using theme editor](https://github.com/mathoudebine/turing-smart-screen-python/wiki/System-monitor-:-themes) to be [shared with the community!](https://github.com/mathoudebine/turing-smart-screen-python/discussions/categories/themes)
* Easy to expand: [custom Python data sources](https://github.com/mathoudebine/turing-smart-screen-python/wiki/System-monitor-:-themes#add-custom-stats-to-a-theme) can be written to pull specific information and display it on themes like any other sensor.
* Auto-detect COM port based on the selected smart screen model.
* Tray icon with Exit option, useful when the program is running in background.

### [> List and preview of included themes](res/themes/themes.md)
<img src="res/themes/3.5inchTheme2/preview.png" height="150" /> <img src="res/themes/Terminal/preview.png" height="150" /> <img src="res/themes/Cyberpunk-net/preview.png" height="150" /> <img src="res/themes/bash-dark-green-gpu/preview.png" height="150" /> <img src="res/themes/Landscape6Grid/preview.png" width="150" /> <img src="res/themes/LandscapeMagicBlue/preview.png" width="150" /> <img src="res/themes/LandscapeEarth/preview.png" width="150" /> ... [view full list](res/themes/themes.md)

**🆕 New Theme**: This fork includes the **NASDisplay** theme, specifically designed for Synology NAS monitoring with optimized layout and positioning!
### [> Themes creation/edition (using theme editor)](https://github.com/mathoudebine/turing-smart-screen-python/wiki/System-monitor-:-themes)
### [> Themes shared by the community](https://github.com/mathoudebine/turing-smart-screen-python/discussions/categories/themes)
<img src="https://user-images.githubusercontent.com/79225820/203648707-6f043068-5c9d-454d-9c0a-3d9ea02ece77.jpg" height="150" /> <img src="https://user-images.githubusercontent.com/121983479/210663324-994c987a-6489-4482-8883-db74ef566014.jpg" height="150" />
<img src="https://user-images.githubusercontent.com/120036534/208128675-897f60cd-5647-40b7-b074-b56b67e775dd.png" height="150" /> <img src="https://user-images.githubusercontent.com/65172896/217549510-149913ac-ef4e-4f61-8f5e-6d768483a02c.png" height="150" /> and more... Share yours!

## Control the display from your Python projects

If you don't want to use your screen for system monitoring, you can just use this project as a module from any Python code to do some simple operations on the display:
- **Display custom picture**
- **Display text**
- **Display horizontal / radial progress bar**
- **Screen rotation**
- Clear the screen (blank)
- Turn the screen on/off
- Display soft reset
- Set brightness
- Set backplate RGB LEDs color (on supported hardware rev.) 

This project will act as an abstraction library to handle specific protocols and capabilities of each supported smart screen models in a transparent way for the user.
Check `simple-program.py` as an example.

### [> Control the display from your code](https://github.com/mathoudebine/turing-smart-screen-python/wiki/Control-screen-from-your-own-code)

## Troubleshooting
If you have trouble running the program as described in the wiki, please check [open/closed issues](https://github.com/mathoudebine/turing-smart-screen-python/issues) & [the wiki Troubleshooting page](https://github.com/mathoudebine/turing-smart-screen-python/wiki/Troubleshooting)

## They're talking about it!

* [Hackaday - Cheap LCD Uses USB Serial](https://hackaday.com/2023/09/11/cheap-lcd-uses-usb-serial/)  


* [CNX Software - Turing Smart Screen – A low-cost 3.5-inch USB Type-C information display](https://www.cnx-software.com/2022/04/29/turing-smart-screen-a-low-cost-3-5-inch-usb-type-c-information-display/)


* [Phazer Tech - Turing Smart Screen Python ](https://phazertech.com/tutorials/turing-smart-screen.html)


## 🤝 Contributing & Fork Information

### **Fork Relationship**
This project is a **fork** of the original [turing-smart-screen-python](https://github.com/mathoudebine/turing-smart-screen-python) project. We maintain compatibility with the original project while adding NAS monitoring capabilities.

### **Contributing to This Fork**
- **Bug Reports**: Report issues specific to NAS monitoring features
- **Feature Requests**: Suggest improvements to NAS monitoring capabilities
- **Code Contributions**: Submit pull requests for NAS-related enhancements
- **Original Project Issues**: For issues unrelated to NAS monitoring, please use the [original repository](https://github.com/mathoudebine/turing-smart-screen-python/issues)

### **License Compliance**
This fork maintains the **GPL-3.0 license** from the original project, which allows:
- ✅ Modifications and derivative works
- ✅ Commercial use
- ✅ Distribution
- ✅ Private use
- ✅ Patent use
- ✅ Commercial use

**Requirements**: Source code must remain open source, and modifications must be licensed under GPL-3.0.
