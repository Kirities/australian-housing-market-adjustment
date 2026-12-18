import unittest
from xml.etree import ElementTree

from analysis import reproduce as study


class HousingTest(unittest.TestCase):
    def setUp(self):
        self.data = study.read_rows("abs-quarterly.csv")

    def test_missing_quarter_fails(self):
        with self.assertRaises(ValueError):
            study.turnover_changes(self.data[1:])

    def test_decomposition(self):
        rows = study.turnover_changes(self.data)
        self.assertEqual(len(rows), 34)
        for row in rows:
            total = sum(row[k] for k in ("established_house_pp", "attached_dwelling_pp", "stock_pp"))
            self.assertAlmostEqual(total, row["turnover_change_pp"], delta=2e-7)
        self.assertEqual(rows[-1]["attached_dwelling_change"], 12083)
        self.assertEqual(rows[-1]["established_house_change"], -8122)
        self.assertAlmostEqual(rows[-2]["turnover_change_pp"], 100*(514763/11123400-510802/10969000))
        self.assertAlmostEqual(rows[-1]["turnover_change_pp"], -0.029875)

    def test_constant_stock(self):
        rows = study.turnover_changes([dict(q, dwelling_stock_count=10000000) for q in self.data])
        self.assertTrue(all(r["stock_pp"] == 0 for r in rows))
        self.assertEqual(rows[-1]["turnover_change_pp"], 0.03961)

    def test_flat_price_ratios_undefined(self):
        annual = study.annualize(self.data)
        rows = study.endpoint_ratios([dict(r, price=1) for r in annual], "test", "price", ["transfers"])
        for row in rows:
            self.assertEqual([row[k] for k in ("base_ratio", "midpoint_ratio", "log_ratio")], [""]*3)

    def test_chart(self):
        chart = ElementTree.parse(study.ROOT / "figures" / "turnover.svg")
        self.assertEqual(len(chart.findall(".//{*}circle")), 51)
