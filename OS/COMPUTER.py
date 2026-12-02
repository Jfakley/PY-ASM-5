import pygame
import configparser
import sys
from tools.unitconversion import convert
from tools.bintools import binary
from tools.datatypes import *

def Main():
    
    # DEBUG
    VERBOSE = True
    
    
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
                    
                case 'X': # Add Value to the High and Low Register
                    
                    d = data.split((1,1))
                    
                    self._reg_['h'] = d[0]
                    self._reg_['l'] = d[1]
                    
                case 'EX': # Add Value to the EX, High and Low Register
                    d = data.split((2,1,1))
                    
                    self._reg_['ex'] = d[0]
                    self._reg_['h'] = d[1]
                    self._reg_['l'] = d[2]
                    
                case 'RX': # Add Value to the RX, EX, High and Low Register
                    data = data.setlen(64)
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
                
                case 'H':
                    return self._reg_['h']
                
                case 'X':
                    
                    l = self._reg_['l']
                    h = self._reg_['h']
                    
                    tmp = h.join(l)
                    
                    return tmp
                
                case 'EX':
                    
                    l = self._reg_['l']
                    h = self._reg_['h']
                    e = self._reg_['ex']
                    
                    
                    tmp = e.join(h)
                    tmp = tmp.join(l)
                    
                    return tmp
                
                case 'RX':
                    
                    l = self._reg_['l']
                    h = self._reg_['h']
                    e = self._reg_['ex']
                    r = self._reg_['rx']
                    
                    tmp = r.join(e)
                    tmp = tmp.join(h)
                    tmp = tmp.join(l)
                    
                    return tmp
            
                case _:
                    raise ValueError(f"{register} is not a valid register segment")
    
    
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
    
    memory = [[0 for row in range(SECTOR_SIZE)] for col in range(round(convert(MEM_SIZE, MEM_UNITS, "B") / SECTOR_SIZE))] # Reserve the memory       
        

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
    
    def memctrl(SL:bool, addr:int, data:int = 0) -> int|None:
        """Loads or retreves a value from memory

        Args:
            SL (bool): Save load flag, 1 saves to mem and 0 Loads
            addr (int): Address in memory
            data (int, optional): Data to save Defaults to 0.

        Returns:
            int : Data loaded from memory
        """
        
        x_comp = addr % SECTOR_SIZE
        y_comp = addr // SECTOR_SIZE
        
        if SL:
            memory[y_comp][x_comp] = data
            
        else:
            return memory[y_comp][x_comp]
     
    def memChunkStore(startAddr:int, data:list) -> int:
        """ Loads a chunk of data into memory

        Args:
            startAddr (int): addres to start loading data into
            data (list): list of data to load

        Returns:
            int: Last addres memory was loaded into
        """
        
        for i in data:
            memctrl(True, startAddr, i)
            startAddr += 1
            
        return startAddr
    
    def diskLoad(file:str, sector) -> list:
        #UNFINISHED
        
        
        tmp = []
        with open(file, 'rb') as f:
            f.seek(sector * SECTOR_SIZE)
            for i in f.read(512):
                tmp.append(i)
            return tmp
        
    def advIP() -> None:
        """ Advance the IP register by one
        """
        IP.store('RX', IP.load('RX') + 1) 
    
    def instGet() -> int:
        """ Get the instruction in memory at addr IP

        Returns:
            int: The instruction oppcode or other data
        """
        return memctrl(False, int(IP.load('RX'))) # pyright: ignore[reportReturnType] Imposible to receive type: None
    
    #
    # Instructions
    #
    
    def MOV(register:register, type:str, data):
        """ Move a data into a register

        Args:
            register (register): The register to load store data in
            type (str): The segment of the register to store data in ie. l, h, x, ex, rx
            data (any): The data to store, or a tuple to move data beteween registers. (register (register), type (str))
        """

        
        if isinstance(data, tuple):
            register.store(type, data[0].load(data[1])) # Loads a value firom 1 register into another
            
        else:
            register.store(type, binary(data)) # Loads a value into the register
        
    #
    # STARTUP 
    #
    
        # Load start seq into memory
    
    bootfile = diskLoad("ASSEMBLER\\src\\TEST", 0)
    memChunkStore(0x7c00, bootfile)
    
    MOV(IP, 'X', 0x7c00)
    
    

    
    pygame.init()
    DISPLAYSERFUCE = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("emulator")
    
    
    
    #
    # MAIN LOOP
    #
    
    while True: 
        v = IP.load('RX')
        if VERBOSE:
            print(IP.load('RX'), instGet())
        
        if int(IP.load('RX')) > (0x7c00 + 20):
            print(int(A.load('L')))
            print(int(C.load('H')))
            pygame.quit()
            sys.exit()
                
        
        match instGet(): # The decision

            #
            # Switch case of doom!
            #
            
            case 0x90:  #NOP | Do nothing
                pass

            #
            #   MOV v -> *l
            #
        
            case 0xB0:  #MOV | al <- dat
                advIP()
                A.store('L', binary(instGet()))
                
            case 0xB1:  #MOV | cl <- dat
                advIP()
                C.store('L', binary(instGet()))
                
            case 0xB2:  #MOV | dl <- dat
                advIP()
                D.store('L', binary(instGet()))
                
            case 0xB3:  #MOV | bl <- dat
                advIP()
                B.store('L', binary(instGet()))
                
            #
            #   MOV v -> *h
            #     
                
            case 0xB4:  #MOV | ah <- dat
                advIP()
                A.store('H', binary(instGet()))
                
            case 0xB5:  #MOV | ch <- dat
                advIP()
                C.store('H', binary(instGet()))
                
            case 0xB6:  #MOV | dh <- dat
                advIP()
                D.store('H', binary(instGet()))
                
            case 0xB7:  #MOV | bh <- dat
                advIP()
                B.store('H', binary(instGet()))

            #
            #   MOV -> *x
            #
             
            case 0xB8:  #MOV | ah <- dat
                advIP()
                A.store('H', binary(instGet()))
                            
            case 0xB9:  #MOV | ch <- dat
                advIP()
                C.store('H', binary(instGet()))
                            
            case 0xBA:  #MOV | dh <- dat
                advIP()
                D.store('H', binary(instGet()))
                            
            case 0xBB:  #MOV | bh <- dat
                advIP()
                B.store('H', binary(instGet()))
            
            

                
                
                
            

                
            
            
        
        advIP() #Advance the IP register to get the new instruction
        

        # event handiler
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT: # Event Quit
                pygame.quit()
                sys.exit()
                


if __name__ == "__main__":
    Main()