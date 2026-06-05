class byte (object):
    
    def __init__ (self, value:int):
        
        """ A byte can store 0x0 to 0xff
        """
        
        self._value = value % (0xff + 1)
            

    def __int__ (self) -> int:
        return self._value
    
    def __str__(self) -> str:
        return str(self._value)

class word (object):
    
    def __init__ (self, value:int):
        
        """ A word can store 0x0 to 0xffff
        """
        
        self._value = value % (0xffff + 1)
            
            
            
    def __int__ (self) -> int:
        return self._value
    
    def __str__(self) -> str:
        return str(self._value)

class dword (object):
    
    def __init__ (self, value:int):
        
        """ A double word can store 0x0 to 0xffffffff
        """
        
        self._value = value % (0xffffffff + 1)
            
            
            
    def __int__ (self) -> int:
        return self._value
    
    def __str__(self) -> str:
        return str(self._value)

class qword (object):
    
    def __init__ (self, value:int):
        
        """ A quad word can store 0x0 to 0xffffffffffffffff
        """
        
        self._value = value % (0xffffffffffffffff + 1)
            
            
            
    def __int__ (self) -> int:
        return self._value
    
    def __str__(self) -> str:
        return str(self._value)

class char (object):
    
    def __init__ (self, value:str):
        
        """ A char can store 1 charicter
        """
        
        if len(value) == 1:
            self._value = value
            
        elif len(value) > 1:
            self._value = value[0]
        
    def __str__(self) -> str:
        return self._value
    
