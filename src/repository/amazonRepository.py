import csv
from pathlib import Path
from datetime import datetime

class AmazonRepository:

    def saveCsv(self, preco : float) -> bool :

        config_path = Path(__file__).resolve().parent.parent.parent / "historico.csv"

        with open(config_path, "a", newline="") as arquivo:
          writer = csv.writer(arquivo)

          writer.writerow([
            f"Data da consulta: {datetime.now()}",
            f"Preço: R$ {preco:.2f}"
          ])

        return True