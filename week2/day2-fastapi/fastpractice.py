from pydantic import BaseModel,Field
from fastapi import FastAPI,HTTPException,status
import uvicorn
import os
from pathlib import Path
import csv
from dotenv import load_dotenv


app = FastAPI()
load_dotenv()



#pydantic vessel class
class Vessel(BaseModel):
    name : str
    imo : int = Field(gt=0,le=9999999)
    type : str
    flag : str
    gross_tonnage : int = Field(gt=0)

#veeselresponse respose pydantic class
class VesselResponse(BaseModel):
    name : str
    imo : int = Field(gt=0,le=9999999)
    type : str
    flag : str
    gross_tonnage : int = Field(gt=0)

class VesselUpdate(BaseModel):
    name : str | None = None
    type : str | None = None
    flag : str| None = None
    gross_tonnage : int | None = Field(default = None, gt=0)


def get_csv_path() -> Path:
    csv_path : Path = Path(__file__).resolve().parent.parent/"day1-python-basics"/"data"/"vessels.csv"
    raw_csv_path :Path = Path(os.getenv("CSV_PATH") or csv_path)
    return raw_csv_path




    
    
    

#converts csv row into vessel object
def parse_row(row : dict[str,str]) -> Vessel:
    vessel = Vessel(name = row["name"].strip(),imo = int(row["imo"].strip()),type = row["type"].strip(),flag = row["flag"].strip(),gross_tonnage= int(row["gross_tonnage"].strip()) )
    return vessel


#reads CSV file and adds vessels(objects) to a dict with imo as key and vessel object as value
def csv_to_dict(csv_path : Path) -> dict[int,Vessel]:
    vessel_dict : dict[int,Vessel] = {}
    with csv_path.open(mode="r",encoding = "utf8",newline = "") as f:
        reader = csv.DictReader(f)

        for row in reader : 
            if None in row:
                raise ValueError(f"THere is an invalid coloumn in {row[None]} ")
            try : 
                vessel = parse_row(row)
                vessel_dict[vessel.imo] = vessel
            except(ValueError,TypeError,AttributeError,KeyError) as exc:
                raise ValueError(f"Invalid value at {row[exc]}")
            
    return vessel_dict


#keeping the CSV in memory 

app.state.vessels = csv_to_dict(get_csv_path())




#deafult starting message
@app.get("/")
def read_root():
    return {"message" : "yo yo yo "}

#health check
@app.get("/health")
def health():
    return {"message" : "everything good, healthy"}



@app.get("/vessels",response_model = list[VesselResponse])
def show_vessels():
    return(app.state.vessels.values())

@app.post("/vessels",response_model=VesselResponse,status_code = status.HTTP_201_CREATED)
def create_vessel(vessel: Vessel):
    if vessel.imo in app.state.vessels:
        raise HTTPException(status_code = 409, detail=f"{vessel.imo} already exists")
    else:
        app.state.vessels[vessel.imo] = vessel
    return (vessel)

@app.patch("/vessels/{imo}",response_model=VesselResponse,status_code = status.HTTP_200_OK)
def update_vessel(imo : int, body:VesselUpdate):
    current = app.state.vessels.get(imo)
    if current == None:
        raise HTTPException(status_code = 404, detail=f"{imo} not found")
    else:
        update = current.model_copy(update = body.model_dump(exclude_unset=True))
        app.state.vessels[imo] = update
    return(update)

@app.get("/vessels/{imo}",response_model=VesselResponse)
def get_vessel(imo :int):
    if imo not in app.state.vessels:
        raise HTTPException(status_code = 404, detail = f"{imo} not found ")
    return(app.state.vessels.get(imo))

@app.delete("/vessels/{imo}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vessel(imo: int):
    if imo not in app.state.vessels:
        raise HTTPException(status_code=404, detail=f"{imo} not found")

    del app.state.vessels[imo]




    



    










        





