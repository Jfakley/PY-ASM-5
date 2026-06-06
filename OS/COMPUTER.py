import pygame
import configparser
import sys
from tools.unitconversion import convert
from tools.bintools import binary
from tools.datatypes import *

def Main():
    
    # TODO
    
    """"

    

    
    
    """
    
    #
    # Inital classes
    #
    
    class register(object):
        
        def __init__(self):
            
            """ CUP register object. 2 8bit registers, 1 16 bit register and 1 32bit register
            """
            self._reg_ = {
                "h": binary(int(byte(0))),  #8bit   1 byte
                "l": binary(int(byte(0))),  #8bit   1 byte
                "ex":binary(int(word(0))),  #16bit  2 byte
                "rx":binary(int(dword(0)))  #32bit  4 byte
            }
        
        
        def store(self, register:str, data:binary):
            """ Store a Binary value

            Args:
                register (str): The ID of the register to store in
                data (binary): The data to store
            """
                    
            match register:
                
                case 'H': # Add Value to High Register
                    self._reg_['h'] = data
                    
                case 'L': # Add Value to Low Register
                    self._reg_['l'] = data
                    
                case 'E': # Add Value to the High and Low Register
                    
                    d = data.split((1,1))
                    
                    self._reg_['h'] = d[0]
                    self._reg_['l'] = d[1]
                    
                case 'EX': # Add Value to the EX, High and Low Register
                    d = data.split((2,1,1))
                    
                    self._reg_['ex'] = d[0]
                    self._reg_['h'] = d[1]
                    self._reg_['l'] = d[2]
                    
                case 'RX': # Add Value to the EX, High and Low Register
                    d = data.split((4,2,1,1))
                    
                    self._reg_['rx'] = d[0]
                    self._reg_['ex'] = d[1]
                    self._reg_['h'] = d[2]
                    self._reg_['l'] = d[3]
                    
        def load(self, register:str) -> binary:
            
            """ Load a binary vale from a register based on what register you give

            Returns:
                Binary: Binary data returned from register
            """
            
            match register:
                case 'L':
                    return self._reg_['l']
                
            raise Exception
    
    
    #
    # Inital vars
    #
    
        # Constants
    CFG = "sys.cfg"
    
        # Read the config
    config = configparser.ConfigParser()
    config.read(CFG)
    
    SECTOR_SIZE = int(config.get("storage", "SECTOR_SIZE"))
    MEM_SIZE = int(config.get("memory", "SIZE"))
    MEM_UNITS = config.get("memory", "UNITS")  
    
    SCREEN_H = int(config.get("screen", "HEIGHT"))
    SCREEN_W = int(config.get("screen", "WIDTH"))
    
        # Vars    

    
        # System data
      
    flags = {
        "CF"        :   bool(0), # Carry flag   
        "R0"        :   bool(0), 
        "PF"        :   bool(0), # Parity flag
        "R1"        :   bool(0),
        "AF"        :   bool(0), # Adjust flag
        "R2"        :   bool(0),
        "ZF"        :   bool(0), # Zero flag
        "SF"        :   bool(0), # Sign flag
        "TF"        :   bool(0), # Trap flag
        "IF"        :   bool(0), # Interupt enable flag
        "DF"        :   bool(0), # Direction flow flag
        "OF"        :   bool(0), # Overflow flag
        "IOPL"      :   [bool(0), bool(0)], # I/O Privlige level
        "NT"        :   bool(0), # Nested task flag
        "R4"        :   bool(0),
        "RF"        :   bool(0), # Resume flag
        "VM"        :   bool(0), # 8086 Virtual mode
        "AC"        :   bool(0), # Alinment check
        "VIF"       :   bool(0), # Virtual inturupt flag
        "VIP"       :   bool(0), # Virtual inturupt pending
        "ID"        :   bool(0), # Able to use CUPID instruction
    }
    
    memory = [[0]*SECTOR_SIZE] * round(convert(MEM_SIZE, MEM_UNITS, "B") / 512) # Reserve the memory       
        

    A   = register()     # Accumulator
    B   = register()     # Base
    C   = register()     # Counter
    D   = register()     # Data
    DI  = register()     # Destionation Index
    SI  = register()     # Source index
    BP  = register()     # Stack Base pointer
    SP  = register()     # Stack pointer
    IP  = register()     # Index pointer
    
    
    #
    # Functions
    #
    
    def memctrl(data:int, addr:list):
        memory[addr[0]][addr[1]] = data
    
    #
    # Instructions
    #
    
    def MOV(register:register, type:str, data):
        """ Move a data into a register

        Args:
            register (register): The register to load store data in
            type (str): The segment of the register to store data in ie. l, h, e, ex, rx
            data (any): The data to store, or a tuple to move data beteween registers. (register (register), type (str))
        """

        
        if isinstance(data, tuple):
            register.store(type, data[0].load(data[1])) # Loads a value firom 1 register into another
            
        else:
            register.store(type, binary(data)) # Loads a value into the register
        
    #
    # STARTUP 
    #
    
    
    pygame.init()
    DISPLAYSERFUCE = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("emulator")
    
    
    
    #
    # MAIN LOOP
    #
    
    while True: 

        # event handiler
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT: # Event Quit
                pygame.quit()
                sys.exit()
                


if __name__ == "__main__":
    Main()