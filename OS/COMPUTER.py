#import pygame
from tools.bintools import binary
from tools.datatypes import *


def Main():
    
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
    
    memory = [[0]*512]*100
    
    class register(object):
        
        def __init__(self):
            self._reg_ = {
                "h": binary(int(byte(0))),  #8bit
                "l": binary(int(byte(0))),  #8bit
                "ex":binary(int(word(0))),  #16bit
                "rx":binary(int(dword(0)))  #32bit
            }
        
        
        def store(self):
            pass
        
        def load(self):
            pass            
        
    registers = {
        'A':    register(),     # Accumulator
        'B':    register(),     # Base
        'C':    register(),     # Counter
        'D':    register(),     # Data
        
        'DI':   register(),     # Destionation Index
        'SI':   register(),     # Source index
        'BP':   register(),     # Stack Base pointer
        'SP':   register(),     # Stack pointer
        'IP':   register(),     # Index pointer
    }
    
    
    
    print(len(memory * 512))
    
    
    
    
    #
    # STARTUP 
    #







if __name__ == "__main__":
    Main()