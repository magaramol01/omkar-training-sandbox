import csv
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Vessel:
    name : str
    imo : int
    type :str
    flag : str
    gross_tonnage : int



def csv_reader(csv_path : Path ) -> list[Vessel]:

    with csv_path.open(mode="r",encoding="utf8",newline="") as f:
        reader = csv.DictReader(f)
        vessels_list = [Vessel(row["name"],int(row["imo"]),row["type"],row["flag"],int(row["gross_tonnage"])) for row in reader]

    return vessels_list





def counter(vessels : list[Vessel]):
    Bulk_carrier = 0
    Container_ship = 0
    Tanker = 0
    General_cargo = 0
    LNG_carrier = 0
    Bulk_carrier_w = 0
    Container_ship_w = 0
    Tanker_w = 0
    General_cargo_w = 0
    LNG_carrier_w = 0
    for x in vessels:
        if x.type=="Bulk Carrier":
            Bulk_carrier +=1
            Bulk_carrier_w += x.gross_tonnage
        elif x.type == "Container Ship":
            Container_ship += 1
            Container_ship_w += x.gross_tonnage
        elif x.type == "Tanker":
            Tanker += 1
            Tanker_w += x.gross_tonnage
        elif x.type == "General Cargo":
            General_cargo += 1
            General_cargo_w += x.gross_tonnage
        elif x.type == "LNG Carrier":
            LNG_carrier += 1
            LNG_carrier_w += x.gross_tonnage

    print(f"Vessel type         count    Total Gross Tonnage \n Bulk Carrier        {Bulk_carrier}          {Bulk_carrier_w}\n Container Ship      {Container_ship}          {Container_ship_w}\n Tanker              {Tanker}          {Tanker_w}\n General Cargo       {General_cargo}          {General_cargo_w}\n LNG Carrier         {LNG_carrier}          {LNG_carrier_w}\n\n TOTAL               {len(vessels)}         {LNG_carrier_w+General_cargo_w+Tanker_w+Container_ship_w+Bulk_carrier_w}")

if __name__ == "__main__":
    csv_path = Path("./data/vessels.csv")
    vessels_list = []
    vessels_list =csv_reader(csv_path)
    counter(vessels_list)

















