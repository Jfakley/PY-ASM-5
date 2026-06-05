import configparser
import sys
import subprocess
from OS.tools.unitconversion import convert
from importlib import metadata

def main():
    
    CFG = "sys.cfg"
    
    
    
    # Read the config
    config = configparser.ConfigParser()
    config.read(CFG)
    
    SECTOR_SIZE = int(config.get("storage", "SECTOR_SIZE"))
    MEM_SIZE = int(config.get("memory", "SIZE"))
    MEM_UNITS = config.get("memory", "UNITS")    
    
    
    # Get any missing packages
    REQUIRED = {"pygame"}
    installed = {pkg.metadata["name"] for pkg in metadata.distributions()}
    missing = REQUIRED - installed
    
    # install missing 
    if missing:
        subprocess.check_call([sys.executable,  "-m", "pip", "install", "--upgrade", "pip"]) #upgrade pip
    
        for pkg in missing:
            print(f"Installing missing package: {pkg}")
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])
    
        
    
    
    
    
    
    
    
if __name__ == "__main__":
    main()