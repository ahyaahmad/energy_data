import csv
import requests

negara = "IDN;MYS;THA;VNM;PHL;SGP"

daftar_data = {
    "EG.ELC.ACCS.ZS": "akses listrik (%)",
    "EG.USE.ELEC.KH.PC": "konsumsi listrik per orang (kWh)",
    "EG.FEC.RNEW.ZS": "porsi energi terbarukan (%)",
    "EG.USE.PCAP.KG.OE": "pemakaian energi per orang (kg setara minyak)",
}

with open("energy_asean.csv", "w", newline="") as file:
    penulis = csv.writer(file)
    penulis.writerow(["negara", "tahun", "jenis_data", "nilai"])

    for kode, nama in daftar_data.items():
        url = f"https://api.worldbank.org/v2/country/{negara}/indicator/{kode}"
        respon = requests.get(url, params={"format": "json", "per_page": 1000}, timeout=30)
        respon.raise_for_status()

        for baris in respon.json()[1]:
            if baris["value"] is not None:
                penulis.writerow([baris["country"]["value"], baris["date"], nama, baris["value"]])

        print("Selesai:", nama)