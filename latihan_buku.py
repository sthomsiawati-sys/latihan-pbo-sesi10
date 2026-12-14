import csv
import json
from dataclasses import dataclass, asdict


@dataclass
class Buku:
    kode: str
    judul: str
    stok: int
    