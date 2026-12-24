import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from check_ids import check, read_bounded, InputError, SAMPLE_CSV, SAMPLE_JSON, SAMPLE_BAD_JSON, MAX_BYTES, MAX_ROWS

def c(target=SAMPLE_JSON, source=SAMPLE_CSV, column="商品ID", field="item_id"):
    return check(source, target, column, field)

class IDCheckTests(unittest.TestCase):
    def test_good(self): self.assertEqual(c()["status"], "MATCH")
    def test_bad(self):
        self.assertEqual([i["code"] for i in c(SAMPLE_BAD_JSON)["issues"]],
                         ["JSON_ID_NOT_STRING","ID_CHANGED_OR_REORDERED"])
    def test_trim_not_applied(self): self.assertEqual(c(b'[{"item_id":" 0001"},{"item_id":"0002"}]')["status"],"REVIEW")
    def test_reorder(self): self.assertEqual(c(b'[{"item_id":"0002"},{"item_id":"0001"}]')["status"],"REVIEW")
    def test_missing(self): self.assertEqual(c(b'[{"x":1},{"item_id":"0002"}]')["issues"][0]["code"],"JSON_ID_MISSING")
    def test_null(self): self.assertEqual(c(b'[{"item_id":null},{"item_id":"0002"}]')["issues"][0]["code"],"JSON_ID_NOT_STRING")
    def test_boolean(self): self.assertEqual(c(b'[{"item_id":true},{"item_id":"0002"}]')["status"],"REVIEW")
    def test_fewer_rows(self): self.assertEqual(c(b'[{"item_id":"0001"}]')["issues"][0]["code"],"ROW_COUNT_MISMATCH")
    def test_more_rows(self): self.assertEqual(c(b'[{"item_id":"0001"},{"item_id":"0002"},{"item_id":"0003"}]')["status"],"REVIEW")
    def test_duplicate_csv(self): self.assertIn("DUPLICATE_ID",[i["code"] for i in c(source="商品ID\n0001\n0001\n".encode())["issues"]])
    def test_duplicate_json_id(self): self.assertIn("DUPLICATE_ID",[i["code"] for i in c(b'[{"item_id":"0001"},{"item_id":"0001"}]')["issues"]])
    def test_empty_id(self): self.assertIn("JSON_ID_EMPTY_OR_TOO_LONG",[i["code"] for i in c(b'[{"item_id":""},{"item_id":"0002"}]')["issues"]])
    def test_long_id(self): self.assertEqual(c(json.dumps([{"item_id":"a"*129},{"item_id":"0002"}]).encode())["status"],"REVIEW")
    def test_duplicate_json_key(self):
        with self.assertRaisesRegex(InputError,"DUPLICATE_JSON_KEY"): c(b'[{"item_id":"0001","item_id":"0002"}]')
    def test_nonfinite(self):
        with self.assertRaisesRegex(InputError,"NONFINITE_JSON_NUMBER"): c(b'[{"item_id":NaN}]')
    def test_bad_csv_header(self):
        with self.assertRaisesRegex(InputError,"INVALID_CSV_HEADER"): c(source=b'id,id\n1,2\n', column="id")
    def test_bad_csv_width(self):
        with self.assertRaisesRegex(InputError,"CSV_ROW_WIDTH"): c(source=b'id,n\n1\n',column="id")
    def test_missing_column(self):
        with self.assertRaisesRegex(InputError,"CSV_COLUMN_MISSING"): c(column="missing")
    def test_utf8(self):
        with self.assertRaisesRegex(InputError,"INVALID_UTF8"): c(source=b"\xff")
    def test_oversize(self):
        with self.assertRaisesRegex(InputError,"INPUT_TOO_LARGE"): c(source=b"x"*(MAX_BYTES+1))
    def test_row_limit(self):
        with self.assertRaisesRegex(InputError,"TOO_MANY_ROWS"): c(source=("id\n"+"a\n"*(MAX_ROWS+1)).encode(),column="id")
    def test_no_rows(self):
        with self.assertRaisesRegex(InputError,"NO_CSV_ROWS"): c(source=b"id\n",column="id")
    def test_json_not_array(self):
        with self.assertRaisesRegex(InputError,"JSON_NOT_ARRAY"): c(b'{"item_id":"0001"}')
    def test_bom(self): self.assertEqual(c(source=b"\xef\xbb\xbf"+SAMPLE_CSV)["status"],"MATCH")
    def test_no_values_or_approval(self):
        r=c(SAMPLE_BAD_JSON)
        self.assertFalse(r["approval_granted"])
        self.assertNotIn("0003",json.dumps(r))
    def test_cli(self):
        script = Path(__file__).with_name("check_ids.py")
        for arg,rc,status in [("match",0,"MATCH"),("review",1,"REVIEW")]:
            p=subprocess.run([sys.executable,str(script),"--demo",arg],capture_output=True,check=False)
            self.assertEqual(p.returncode,rc)
            self.assertEqual(json.loads(p.stdout)["status"],status)
    def test_cli_real_files(self):
        script = Path(__file__).with_name("check_ids.py")
        with tempfile.TemporaryDirectory() as d:
            csv_path=Path(d)/"source.csv"; json_path=Path(d)/"candidate.json"
            csv_path.write_bytes(SAMPLE_CSV); json_path.write_bytes(SAMPLE_BAD_JSON)
            p=subprocess.run([sys.executable,str(script),"--csv",str(csv_path),"--json",str(json_path),"--csv-column","商品ID","--json-field","item_id"],capture_output=True,check=False)
            self.assertEqual(p.returncode,1)
            self.assertEqual(json.loads(p.stdout)["status"],"REVIEW")
            self.assertEqual(csv_path.read_bytes(),SAMPLE_CSV)
            self.assertEqual(json_path.read_bytes(),SAMPLE_BAD_JSON)
    def test_not_regular_file(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(InputError,"NOT_REGULAR_FILE"): read_bounded(d)
    def test_cli_invalid(self):
        script=Path(__file__).with_name("check_ids.py")
        p=subprocess.run([sys.executable,str(script),"--demo","match","--csv","x"],capture_output=True,check=False)
        self.assertEqual(p.returncode,2)
        self.assertEqual(json.loads(p.stdout)["status"],"INVALID_INPUT")
if __name__ == "__main__": unittest.main()
