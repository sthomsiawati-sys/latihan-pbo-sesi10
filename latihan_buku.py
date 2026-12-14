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


if __name__ == "__main__":
    daftar = muat_csv("buku.csv")
    print(daftar)  