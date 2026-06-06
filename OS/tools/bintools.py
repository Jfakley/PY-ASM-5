class binary(object):
    
    def __init__(self, value:int|str):
        
        """ A binary object

        Raises:
            OverflowError: The number entered was greater than 2^64
        """
        
        if isinstance(value, int):
        
            tmp = bin(value)[2:] # Remove 0b
            tlen = len(tmp)
            
            if tlen in [8, 16, 32, 64]:
                self._value = tmp
            
            elif tlen < 8:
                self._value = ('0' * (8 - tlen)) + tmp
                
            elif tlen < 16:
                self._value = ('0' * (16 - tlen)) + tmp
                
            elif tlen < 32:
                self._value = ('0' * (32 - tlen)) + tmp
                
            elif tlen < 64:
                self._value = ('0' * (8 - tlen)) + tmp
                
            elif tlen > 64:
                raise OverflowError()
            
        else:
            self._value = value
        
    def __str__(self) -> str:
        return self._value
    
    def __int__(self):
        return int(self._value, base=2)
    
    def __add__(self, other) -> "binary": #binary add
        if  isinstance(other, int):
            return binary(int(self._value, base=2) + other)
        
        elif isinstance(other, binary):
            return binary(int(self._value, base=2) + int(str(other), base=2))
        
        else:
            raise TypeError(f"Operator \"+\" not supported for types Binary and {type(other)}")
        
    def join(self, other:"binary") -> "binary": # Concatinate
        """Concatonates 2 binary numbers together
        example:
            0001 + 1100 = 00011100

        Args:
            other (binary): the other number to join

        Returns:
            binary: the 2 numbers now concatinated
        """
        return binary(self._value + str(other))
    
    def setlen(self, lnegth:int) -> "binary":
        """Set the lenght of a given binary value

        Args:
            lnegth (int): Lengh the binary data should be in bits

        Returns:
            binary: The binary data now at the correct length
        """
        tlen = len(self._value)
        
        if tlen == lnegth:
            return binary(self._value)

        elif tlen > lnegth:
            return binary(self._value[(tlen - lnegth):])
            
        else:
            return binary(('0' * (lnegth - tlen)) + self._value)
            
    def split(self, segments:tuple) -> list:
        
        """Split a binary number by bytes given in a tupple
        example: 1111111110000000011111111 (1,2) -> [11111111,0000000011111111]

        Raises:
            IndexError: The values in the tupple exeded the length of the binary number or under exeded it

        Returns:
            List: A list of binary numbers broken up based on the tupple provided
        """
        
        ret = []
        tmp = '' # Temporaroly store binary before appending
        count = 0 # What tupple idex are we on
        if len(self._value) == (sum(segments)* 8):
            for bit in str(self._value):
                tmp += bit
                if (len(tmp) / 8) == segments[count]:
                    ret.append(binary(tmp))
                    count += 1
                    tmp = ''
            return ret
        else:
            raise IndexError("Too many or not enough segments")
                        
    @property
    def size(self) -> int:
        """Returns the bit value of the number

        Returns:
            int: number of bits
        """
        return len(self._value)
    
    @property
    def bsize(self) -> int:
        return int(len(self._value) / 8)