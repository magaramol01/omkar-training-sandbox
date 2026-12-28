from dataclasses import dataclass
import csv 
from pathlib import Path



@dataclass
class Vessel:
    name : str
    imo : int
    type : str
    flag : str
    gross_tonnage : int

def parse_row(row : dict[str,str]) -> Vessel:
    return Vessel(name=row["name"].strip(),imo=int(row["imo"].strip()),type=(row["type"].strip()),flag=(row["flag"].strip()),gross_tonnage=int(row["gross_tonnage"].strip()))






def csv_reader(csv_path : Path) -> list[Vessel]:

    vessel_list = []
    with csv_path.open(mode="r",encoding="utf-8",newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            #if there is an extra value in a row outside fo name,imo,type,flag,gross_tonnage,++
            if None in row :
                raise ValueError(f"EXTRA VALUE IN ROW {row[None]}")
            #rest errors eg(no value, wrong type of data,missing key)
            try:
                vessel_list.append(parse_row(row))
            except(KeyError,ValueError,AttributeError,TypeError) as exc:
                raise ValueError(f"Invalid value at {row} : {exc}") from exc

    return vessel_list


def vessel_count(vessel_list: list[Vessel])->tuple[dict[str,int],dict[str,int],int,int]:
    Ship_count : dict[str:int] = {}
    Weight_count : dict[str:int] = {}

    for ship in vessel_list:
        #checks if shiptype is there if yes then add 1 if not add type to the dict and then 
        Ship_count[ship.type] = Ship_count.get(ship.type,0)+1
        Weight_count[ship.type] = Weight_count.get(ship.type,0)+ship.gross_tonnage

    total_weight = 0
    total_vessels = 0
    
    total_weight = sum(Weight_count.values())
    total_vessels += sum(Ship_count.values())
        
    counts = (Ship_count,Weight_count,total_weight,total_vessels)
    return counts



def print_count(counts :tuple[dict[str,int],dict[str,int],int,int] ) -> None:

    Ship_count,Weight_count,total_weight,total_vessels = counts

    print(f"      type       count      gross tonnage      \n\n      tanker          {Ship_count.get('Tanker')}         {Weight_count.get('Tanker')}\n      Container      {Ship_count.get('Container Ship')}      {Weight_count.get('Container Ship')}\n      Bulk Carrier   {Ship_count.get('Bulk Carrier')}      {Weight_count.get('Bulk Carrier')}\n      LNG            {Ship_count.get('LNG Carrier')}      {Weight_count.get('LNG Carrier')}\n      General Cargo   {Ship_count.get('General Cargo')}      {Weight_count.get('General Cargo')}\n\n      Total      {total_vessels}      {total_weight}")



if __name__ == "__main__":
    csv_path : Path = Path(__file__).resolve().parent.parent/"data"/"vessels.csv"
    vessel_list = csv_reader(csv_path)
    print_count(vessel_count(vessel_list))


    


    










        


