# synology_monitor.py
import requests
import time

class SynologyMonitor:
    def __init__(self, host, username, password):
        self.base_url = f"{host}/webapi"
        self.username = username
        self.password = password
        self.sid = None
        self.last_login = 0
        self.login_timeout = 3600  # 1 hour

    def login(self):
        # Only login if we don't have a session or if it's expired
        current_time = time.time()
        if self.sid is None or (current_time - self.last_login) > self.login_timeout:
            # Try different session types for non-admin users
            sessions = ["FileStation", "DownloadStation", "Core"]
            
            for session in sessions:
                # Retry logic with exponential backoff
                max_retries = 3
                for attempt in range(max_retries):
                    try:
                        url = f"{self.base_url}/auth.cgi"
                        params = {
                            "api": "SYNO.API.Auth",
                            "version": "3",  # Use version 3 which was confirmed working
                            "method": "login",
                            "account": self.username,
                            "passwd": self.password,
                            "session": session,
                            "format": "sid"
                        }
                        
                        print(f"Attempting to login with session: {session} (attempt {attempt + 1}/{max_retries})")
                        r = requests.get(url, params=params, timeout=30)  # Increased from 10 to 30 seconds
                        print(f"Response status: {r.status_code}")
                        
                        response_data = r.json()
                        if response_data.get("success"):
                            self.sid = response_data["data"]["sid"]
                            self.last_login = current_time
                            self.session_type = session
                            print(f"Login successful with session: {session}")
                            return
                        else:
                            error_code = response_data.get('error', {}).get('code', 'Unknown')
                            print(f"Session {session} failed with error {error_code}")
                            break  # Don't retry on API errors, try next session
                            
                    except requests.exceptions.Timeout:
                        print(f"Session {session} timeout (attempt {attempt + 1}/{max_retries})")
                        if attempt < max_retries - 1:
                            wait_time = 2 ** attempt  # Exponential backoff: 1, 2, 4 seconds
                            print(f"Waiting {wait_time} seconds before retry...")
                            time.sleep(wait_time)
                        else:
                            print(f"Session {session} failed after {max_retries} attempts")
                    except Exception as e:
                        print(f"Session {session} exception: {str(e)}")
                        break  # Don't retry on other exceptions
            
            raise Exception("All login attempts failed")

    def _get(self, api, method="get", version="1", extra_params=None):
        self.login()
        url = f"{self.base_url}/entry.cgi"
        params = {
            "api": api,
            "version": version,
            "method": method,
            "_sid": self.sid
        }
        if extra_params:
            params.update(extra_params)
        
        # Retry logic with exponential backoff
        max_retries = 3
        for attempt in range(max_retries):
            try:
                print(f"Making API call to {api} (attempt {attempt + 1}/{max_retries})")
                r = requests.get(url, params=params, timeout=30)  # Increased from 10 to 30 seconds
                print(f"API response status: {r.status_code}")
                
                response_data = r.json()
                if not response_data.get("success"):
                    error_code = response_data.get('error', {}).get('code', 'Unknown')
                    error_msg = response_data.get('error', {}).get('errors', [{}])[0].get('reason', 'Unknown error')
                    raise Exception(f"API call failed: {api} - {error_code} - {error_msg}")
                return response_data["data"]
            except requests.exceptions.Timeout:
                print(f"API call timeout (attempt {attempt + 1}/{max_retries})")
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff: 1, 2, 4 seconds
                    print(f"Waiting {wait_time} seconds before retry...")
                    time.sleep(wait_time)
                else:
                    raise Exception(f"API call failed after {max_retries} attempts: {api}")
            except requests.exceptions.RequestException as e:
                raise Exception(f"Network error during API call: {str(e)}")
            except Exception as e:
                raise Exception(f"API call error: {str(e)}")

    def get_system_info(self):
        """Get basic system information - with admin permissions if available"""
        try:
            system_info = {}
            
            # Try to get system utilization (works with admin permissions)
            try:
                util = self._get("SYNO.Core.System.Utilization")
                print(f"Raw utilization data: {util}")
                
                # Handle different response formats
                if isinstance(util, dict):
                    cpu_data = util.get("cpu", {})
                    memory_data = util.get("memory", {})
                    temp_data = util.get("temperature", {})
                    
                    # Get network data
                    network_data = util.get("network", [])
                    network_rx = 0
                    network_tx = 0
                    if isinstance(network_data, list) and len(network_data) > 0:
                        total_net = next((net for net in network_data if net.get("device") == "total"), {})
                        network_rx = total_net.get("rx", 0)
                        network_tx = total_net.get("tx", 0)
                    
                    system_info.update({
                        "cpu_usage": cpu_data.get("user_load", 0) if isinstance(cpu_data, dict) else 0,
                        "ram_usage": memory_data.get("real_usage", 0) if isinstance(memory_data, dict) else 0,
                        "ram_total": memory_data.get("total", 0) if isinstance(memory_data, dict) else 0,
                        "ram_used": memory_data.get("real_usage", 0) if isinstance(memory_data, dict) else 0,
                        "temperature": temp_data.get("cpu", 0) if isinstance(temp_data, dict) else 0,
                        "network_rx": network_rx,
                        "network_tx": network_tx,
                        "connected": True
                    })
                    print("✓ System utilization available (admin permissions detected)")
                else:
                    print(f"Unexpected utilization data format: {type(util)}")
                    system_info.update({
                        "cpu_usage": 0,
                        "ram_usage": 0,
                        "ram_total": 0,
                        "ram_used": 0,
                        "temperature": 0,
                        "network_rx": 0,
                        "network_tx": 0,
                        "connected": True
                    })
            except Exception as e:
                print(f"System utilization not available: {str(e)}")
                # Fallback for non-admin users
                system_info.update({
                    "cpu_usage": 0,
                    "ram_usage": 0,
                    "ram_total": 0,
                    "ram_used": 0,
                    "temperature": 0,
                    "network_rx": 0,
                    "network_tx": 0,
                    "connected": True
                })
            
            # Try to get basic system info
            try:
                sys = self._get("SYNO.Core.System")
                print(f"Raw system data: {sys}")
                if isinstance(sys, dict):
                    system_info["uptime"] = sys.get("uptime", 0)
                else:
                    system_info["uptime"] = 0
                print("✓ System info available (admin permissions detected)")
            except Exception as e:
                print(f"System info not available: {str(e)}")
                system_info["uptime"] = 0
            
            return system_info
        except Exception as e:
            raise Exception(f"Failed to get system info: {str(e)}")

    def get_storage_info(self):
        """Get storage information - with admin permissions if available"""
        try:
            # Try to get detailed storage info (works with admin permissions)
            try:
                storage = self._get("SYNO.Storage.CGI.Storage", extra_params={"method": "load_info"})
                print(f"Raw storage data: {storage}")
                
                volumes = []
                if isinstance(storage, dict) and "volumes" in storage:
                    for vol in storage.get("volumes", []):
                        if isinstance(vol, dict) and "size" in vol:
                            size_data = vol["size"]
                            if isinstance(size_data, dict):
                                total_bytes = size_data.get("total", 0)
                                used_bytes = size_data.get("used", 0)
                                
                                # Handle both string and numeric values
                                if isinstance(total_bytes, str):
                                    total_bytes = int(total_bytes) if total_bytes.isdigit() else 0
                                if isinstance(used_bytes, str):
                                    used_bytes = int(used_bytes) if used_bytes.isdigit() else 0
                                
                                total_gb = int(total_bytes / (1024**3)) if total_bytes > 0 else 0
                                used_gb = int(used_bytes / (1024**3)) if used_bytes > 0 else 0
                                free_gb = total_gb - used_gb
                                usage_percent = (used_gb / total_gb * 100) if total_gb > 0 else 0
                                
                                volumes.append({
                                    "name": vol.get("name", "Volume"),
                                    "total_gb": total_gb,
                                    "used_gb": used_gb,
                                    "free_gb": free_gb,
                                    "usage_percent": usage_percent,
                                    "status": vol.get("status", "Unknown"),
                                    "path": vol.get("path", ""),
                                    "access_level": "Admin Access"
                                })
                
                if volumes:
                    print("✓ Detailed storage info available (admin permissions detected)")
                    return volumes
                else:
                    print("No volume data found in storage response")
                    raise Exception("No volume data available")
                
            except Exception as e:
                print(f"Detailed storage info not available: {str(e)}")
                # Fallback to FileStation API for non-admin users
                storage_info = self._get("SYNO.FileStation.List", extra_params={
                    "method": "list_share",
                    "version": "2"
                })
                
                volumes = []
                for share in storage_info.get("shares", []):
                    share_name = share.get("name", "Unknown")
                    share_path = share.get("path", "")
                    
                    if share_name == "home" or share_path.startswith("/home"):
                        volumes.append({
                            "name": share_name,
                            "total_gb": 0,
                            "used_gb": 0,
                            "free_gb": 0,
                            "usage_percent": 0,
                            "status": "Accessible",
                            "path": share_path,
                            "access_level": "Read/Write"
                        })
                
                if not volumes:
                    volumes.append({
                        "name": "No Access",
                        "total_gb": 0,
                        "used_gb": 0,
                        "free_gb": 0,
                        "usage_percent": 0,
                        "status": "No Access",
                        "path": "",
                        "access_level": "None"
                    })
                
                return volumes
                
        except Exception as e:
            raise Exception(f"Failed to get storage info: {str(e)}")

    def get_disk_health(self):
        """Get disk health information - with admin permissions if available"""
        try:
            disks = []
            
            # Try to get detailed disk info (works with admin permissions)
            try:
                disk_info = self._get("SYNO.Storage.CGI.Storage", extra_params={"method": "load_info"})
                
                for disk in disk_info.get("disks", []):
                    disk_data = {
                        "name": disk.get("name", "Unknown"),
                        "model": disk.get("model", "Unknown"),
                        "size_gb": int(disk.get("size", 0) / (1024**3)),
                        "temperature": disk.get("temp", 0),  # Use "temp" not "temperature"
                        "status": disk.get("status", "Unknown"),
                        "health": disk.get("health", "Unknown")
                    }
                    disks.append(disk_data)
                
                print("✓ Disk health info available (admin permissions detected)")
                
            except Exception as e:
                print(f"Disk health info not available: {str(e)}")
            
            return disks
        except Exception as e:
            return []

    def get_summary(self):
        """Get comprehensive NAS summary - adapts to available permissions"""
        try:
            system_info = self.get_system_info()
            storage_info = self.get_storage_info()
            disk_health = self.get_disk_health()
            
            # Check if we have admin permissions
            has_admin_access = system_info.get("cpu_usage", 0) > 0 or system_info.get("ram_usage", 0) > 0
            
            if has_admin_access:
                # Calculate total storage for admin users
                total_storage = sum(vol["total_gb"] for vol in storage_info)
                used_storage = sum(vol["used_gb"] for vol in storage_info)
                overall_usage = (used_storage / total_storage * 100) if total_storage > 0 else 0
                
                # Calculate drive health summary
                healthy_drives = len([d for d in disk_health if d['status'] == 'normal'])
                total_drives = len(disk_health)
                health_status = f"{healthy_drives}/{total_drives} OK" if total_drives > 0 else "N/A"
                
                return {
                    "CPU": f"{system_info['cpu_usage']:.1f}%",
                    "RAM": f"{system_info['ram_usage']:.1f}%",
                    "RAM_Total": f"{system_info['ram_total'] / (1024**3):.1f}GB",
                    "Health": health_status,
                    "Storage_Total": f"{total_storage}GB",
                    "Storage_Used": f"{used_storage}GB",
                    "Storage_Usage": f"{overall_usage:.1f}%",
                    "CPU_Temp": f"{system_info['temperature']:.1f}°C" if system_info['temperature'] > 0 else "N/A",
                    "Disk_Temp": f"{disk_health[0]['temperature']}°C/{disk_health[1]['temperature']}°C" if len(disk_health) >= 2 and all(d['temperature'] > 0 for d in disk_health[:2]) else "N/A",
                    "Network_RX": f"{system_info['network_rx']} B/s",
                    "Network_TX": f"{system_info['network_tx']} B/s",
                    "Disk_Count": len(disk_health),
                    "Share_Count": len(storage_info),
                    "Accessible_Shares": len([vol for vol in storage_info if vol["status"] == "Accessible"]),
                    "Connection_Status": "Connected",
                    "Access_Level": "Admin Access"
                }
            else:
                # Limited access summary
                total_shares = len(storage_info)
                accessible_shares = len([vol for vol in storage_info if vol["status"] == "Accessible"])
                
                return {
                    "CPU": "N/A (Limited Access)",
                    "RAM": "N/A (Limited Access)",
                    "RAM_Total": "N/A (Limited Access)",
                    "Health": "N/A (Limited Access)",
                    "Storage_Total": "N/A (Limited Access)",
                    "Storage_Used": "N/A (Limited Access)",
                    "Storage_Usage": "N/A (Limited Access)",
                    "CPU_Temp": "N/A (Limited Access)",
                    "Disk_Temp": "N/A",
                    "Network_RX": "N/A (Limited Access)",
                    "Network_TX": "N/A (Limited Access)",
                    "Disk_Count": len(disk_health),
                    "Share_Count": total_shares,
                    "Accessible_Shares": accessible_shares,
                    "Connection_Status": "Connected",
                    "Access_Level": "Limited (Non-admin user)"
                }
        except Exception as e:
            raise Exception(f"Failed to get NAS summary: {str(e)}")

    def get_detailed_info(self):
        """Get all detailed information for debugging"""
        try:
            system_info = self.get_system_info()
            storage_info = self.get_storage_info()
            disk_health = self.get_disk_health()
            
            return {
                "system": system_info,
                "storage": storage_info,
                "disks": disk_health
            }
        except Exception as e:
            raise Exception(f"Failed to get detailed info: {str(e)}")
