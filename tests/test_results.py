import ast, csv, gzip, json, unittest, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sonuclar"


def rows(name):
    with (OUT / name).open(encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


class ResultsTest(unittest.TestCase):
    def test_ranking(self):
        scores = sorted(rows("V2/puanlar.csv"), key=lambda x: -float(x["puan"]))
        labels = [int(s["etiket"]) for s in scores]
        self.assertEqual((len(labels), sum(labels)), (23045, 1463))
        metrics = rows("V2/karsilastirma.csv")[-1]
        for pct in (5, 10, 20):
            k = round(len(labels) * pct / 100)
            found = sum(labels[:k])
            self.assertEqual(found, int(metrics[f"bulunan_{pct}"]))
            self.assertAlmostEqual(found / sum(labels), float(metrics[f"yakalama_{pct}"]))

    def test_thresholds(self):
        scores = rows("V2/puanlar.csv")
        for row in rows("V2/esikler.csv"):
            counts = [0] * 4
            for item in scores:
                pred = float(item["puan"]) >= float(row["esik"])
                counts[2 * int(item["etiket"]) + pred] += 1
            self.assertEqual(counts, [int(row[x]) for x in ("TN","FP","FN","TP")])

    def test_topics(self):
        topics = rows("V3/konular.csv")
        self.assertEqual(sum(t["konu"] != "-1" for t in topics), 22)
        self.assertEqual(sum(int(t["adet"]) for t in topics), 2304)
        with gzip.open(ROOT / "veri/YR3_veri.json.gz") as stream:
            data = json.load(stream)
        self.assertEqual(len(set(r[0] for r in data)), 2304)
        self.assertEqual(sum(r[2] for r in data), 1213)

    def test_archives(self):
        for n in (2,3,4,41):
            with zipfile.ZipFile(OUT / f"YR{n}_sonuc.zip") as z:
                for name in z.namelist():
                    self.assertEqual(z.read(name), (OUT / f"V{n}" / name).read_bytes())

    def test_notebooks(self):
        notebooks = list((ROOT / "notebooks").glob("*.ipynb"))
        self.assertEqual(len(notebooks), 8)
        for path in notebooks:
            for cell in json.loads(path.read_text(encoding="utf-8"))["cells"]:
                if cell["cell_type"] == "code":
                    code = "".join(cell["source"])
                    ast.parse("\n".join(l for l in code.splitlines() if not l.startswith(("!", "%"))), str(path))
