import subprocess

# Stop the NetworkManager service, change the MAC address of wlan0 to a random value, and then restart the NetworkManager service
print("Changing MAC address of wlan0 to a random value...")
oldmac = subprocess.check_output(["cat", "/sys/class/net/wlan0/address"]).decode().strip()
print("Old MAC address: {oldmac}")
subprocess.run(["service", "NetworkManager", "stop"])
subprocess.run(["macchanger", "-r", "wlan0"])
subprocess.run(["service", "NetworkManager", "start"])
newmac = subprocess.check_output(["cat", "/sys/class/net/wlan0/address"]).decode().strip()
if oldmac == newmac:
    print("MAC address change failed.")
else:
    print("New MAC address: {newmac}")

subprocess.run(["apt", "update", "-y", "&&", "apt", "upgrade", "-y"])


