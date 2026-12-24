from readvessels import parse_row,csv_reader,vessel_count,Vessel
from pathlib import Path

def test_parse_row():



    test_vessel={"name":"Aurora Drift","imo":"9100001","type":"Bulk Carrier","flag":"Panama","gross_tonnage":"32500"}
    parse_row(test_vessel)

    assert parse_row(test_vessel) == Vessel(
        name="Aurora Drift",
        imo =9100001,
        type="Bulk Carrier",
        flag ="Panama",
        gross_tonnage=32500
    )

def test_csv_reader_and_count(tmp_path:Path):

    csv_file = tmp_path / "vessels.csv"
    csv_file.write_text(
        "name,imo,type,flag,gross_tonnage\n"
        "coolship,12345,Carrier,SG,20000\n"
        "coolership,12346,Carrier,US,10000\n"
        "coolestship,12347,Cargo,SG,29999\n",
        encoding="utf-8",
    )

    vessels = csv_reader(csv_file)
    (ship_count,weight_count,total_weight,total_ships) = vessel_count(vessels)

  

    assert total_ships == 3
    assert total_weight == 59999
    assert ship_count == {"Carrier":2,"Cargo":1}
    assert weight_count == {"Carrier":30000,"Cargo":29999}


