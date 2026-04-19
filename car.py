class vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage


modelx=vehicle(300,60)
modely=vehicle(360,50)

print("modelx's speed and mileage=",modelx.max_speed,modelx.mileage,"respectively")

print("modely's speed and mileage=",modely.max_speed,modely.mileage,"respectively")

