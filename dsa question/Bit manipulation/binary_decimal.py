def convert2Decimal(x:str)->int:
    decimal_number=0
    last_digit=len(x)-1
    power=0
    while last_digit>=0:
        num=int(x[last_digit])*(2**power)
        decimal_number+=num
        power+=1
        last_digit-=1

    return decimal_number

x=[1,0,1]
print(convert2Decimal(x))