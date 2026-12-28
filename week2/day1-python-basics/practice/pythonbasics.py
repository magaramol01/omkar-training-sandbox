from dataclasses import dataclass

#comprehnsion
#[expression for value in range if condition]

#doubles = [x*2 for x in range(1,10)]
#print(doubles)

# using if conditions 

#family = ["Omkar","Abhinay","Megha","Sunil"]
#children = [x for x in family if x[0] in ("O","A")]
#print(children)


#vessels = [{"name": "MV Triton", "flag": "PA", "gt": 42000}, {"name": "SS Coral", "flag": "SG", "gt": 18500}, {"name": "MV Orion", "flag": "PA", "gt": 9500}]
#pa_flagged = [x["name"] for x in vessels if x["flag"]=="PA" and x["gt"] >=20000]
#print(pa_flagged)

#f-string - lets you format and put different variables in strings 

#vessels = [{"name": "MV Triton", "flag": "PA", "gt": 42000}, {"name": "SS Coral", "flag": "SG", "gt": 18500}, {"name": "MV Orion", "flag": "PA", "gt": 9500}]
#pa_flagged = [f"{x["name"]},{x["flag"]}" for x in vessels if x["flag"]=="PA" and x["gt"] >=20000]
#print(pa_flagged)


class vessel:
    category = "ship"

    def __init__(self,name,flag,gt):
        self.name = name 
        self.flag = flag
        self.gt = gt
    def __repr__(self):
        return f"{self.name} \n{self.flag}\n{self.gt}"
    
v1 = vessel("MV Triton","PA",42000)
v2 = vessel("SS Coral","SG",18500)




@dataclass
class cars:
    brand: str 
    model: str
    weight: int
    is_electric: bool
    category:str = "car"

c1 = cars("tesla","y",2000,True)


def is_heavy(weight :int, max_weight:int = 1000) -> bool:
    if weight > max_weight : return True
    else: return False

try:
    value = is_heavy(c1.weight)
except TypeError as err:
    raise TypeError("PLEASE PUT AN INTEGER VAlUE") from err
else:
    print(value)
finally:
    print("exception gone through")




is_heavy(c1.weight)

