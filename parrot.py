class parrot:

    spieces="bird"


    def __init__(self,name,age):
        self.name=name
        self.age=age


wood=parrot("wood",14)
dour=parrot("dour",17)


print("{}'s age is {}".format(wood.name,wood.age))
print("{}'s age is {}".format(dour.name,dour.age))
print("there spieces is:",wood.spieces,dour.spieces)
