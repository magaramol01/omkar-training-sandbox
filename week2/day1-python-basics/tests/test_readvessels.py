from readvessels import Vessel,counter,csv_reader

def test_csv_reader(tmp_path):
    csv_file = tmp_path / "testing.csv"
    csv_file.write_text("name,imo,type,flag,gross_tonnage\n"
    "Aurora Drift,9100001,Bulk Carrier,Panama,32500\n"
    "Blue Marlin Star,9100012,Container Ship,Liberia,54200\n",encoding = "utf-8")
    test_vessels =csv_reader(csv_file)
    assert test_vessels == [Vessel(name='Aurora Drift', imo=9100001, type='Bulk Carrier', flag='Panama', gross_tonnage=32500), Vessel(name='Blue Marlin Star', imo=9100012, type='Container Ship', flag='Liberia', gross_tonnage=54200)]

def test_counter(capsys):
    sample_vessels = [
        Vessel("Aurora Drift", 9100001, "Bulk Carrier", "Panama", 32500),
        Vessel("Coral Whisper", 9100024, "Tanker", "Marshall Islands", 61800),
    ]

    counter(sample_vessels)

    output = capsys.readouterr().out
    assert "Bulk Carrier" in output
    assert "32500" in output
    assert "Tanker" in output
    assert "61800" in output

