class rome:
    def __init__(self, number):
        self.number = number
    
    def convert(self):
        
        numerals = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]
        
        translation = ""
        
        for val, letter in numerals:
            while self.number >= val:
                translation = translation + letter
                self.number = self.number - val
        
        return translation
    
inp = int(input("enter in an integer that is greater than 0 and less than 4000:"))

while True:
    if inp <= 0 or inp >= 4000:
        print("it has to be greater than 0 and less than 4000")
    else:
        break
    inp = int(input("try again: "))

num = rome(inp)

print(num.convert())