import csv
import json
from dataclasses import dataclass, asdict


@dataclass
class Buku:
    kode: str
    judul: str
    stok: int


def muat_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [Buku(b["kode"], b["judul"], int(b["stok"]))
                for b in csv.DictReader(f)]

def simpan_json(path, daftar):
    data = [asdict(b) for b in daftar]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def muat_json(path):
    with open(path, encoding="utf-8") as f:
        return [Buku(**d) for d in json.load(f)]

def muat_aman(path):
    try:
        return muat_json(path)
    except FileNotFoundError:
        print("Berkas belum ada, memulai dengan data kosong.")
        return []
    except json.JSONDecodeError as err:
        print(f"JSON rusak di baris {err.lineno}: {err.msg}")
    except (TypeError, KeyError, ValueError, UnicodeDecodeError) as err:
        print("Data tidak sesuai:", err)
    except OSError as err:
        print("Kesalahan I/O:", err)
    return None

if __name__ == "__main__":                             # BLOK BARU (Langkah 7)
    daftar = muat_csv("buku.csv")
    simpan_json("buku.json", daftar)

    hasil = muat_aman("buku.json")
    if hasil is None:
        print("Pemuatan gagal, berkas tidak ditimpa.")
    else:
        print(hasil)
        print("Sama persis?", hasil == daftar)

    print("--- uji berkas hilang ---")
    print(muat_aman("tidak_ada.json"))

    print("--- uji JSON rusak ---")
    with open("rusak.json", "w", encoding="utf-8") as f:
        f.write("[{")
    print(muat_aman("rusak.json"))