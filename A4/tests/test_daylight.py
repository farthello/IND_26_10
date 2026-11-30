import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import ifcopenshell
import ifcopenshell.guid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from analyse_model.src.main import analyse_model
from common.registry import FUNCTION_NAMES
from common._recording import ACTIVE_RECORDS
from runall import run_analyses
from run_ifc_analysis.src.main import run_ifc_analysis


class AnalysisTests(unittest.TestCase):
    def test_model_is_preserved_and_result_is_json_serializable(self):
        model = ifcopenshell.file(schema="IFC4")
        guid = ifcopenshell.guid.new()
        model.create_entity("IfcSpace", GlobalId=guid, Name="Office")
        before = model.to_string()
        with patch("analyse_model.src.main.get_element_bbox", return_value=None):
            result = analyse_model(model)
        json.dumps(result, allow_nan=False)
        self.assertEqual(model.to_string(), before)
        self.assertEqual(result["rooms"][0]["global_id"], guid)
        self.assertIsNone(result["rooms"][0]["floor_area"])
        self.assertEqual(result["total_rooms"], 1)

    def test_empty_model_runner_writes_only_function_json(self):
        with tempfile.TemporaryDirectory() as directory:
            run_analyses(ifcopenshell.file(schema="IFC4"), directory)
            files = {p.relative_to(directory).as_posix() for p in Path(directory).rglob('*') if p.is_file()}
            self.assertEqual(files, {f'{name}/results/result_{name}.json' for name in FUNCTION_NAMES})
            output = Path(directory) / 'analyse_model/results/result_analyse_model.json'
            record = json.loads(output.read_text())
            self.assertEqual(record['call_count'], 1)
            self.assertEqual(record['calls'][0]['output']['total_rooms'], 0)

    def test_default_destination_is_the_function_root(self):
        with patch('runall.write_function_results') as write:
            run_analyses(ifcopenshell.file(schema="IFC4"))
        self.assertEqual(write.call_args.args[1], ROOT)

    def test_analysis_failure_does_not_write_results(self):
        with patch('runall.analyse_model', side_effect=ValueError('bad model')):
            with patch('runall.write_function_results') as write:
                with self.assertRaisesRegex(ValueError, 'bad model'):
                    run_analyses(None)
        write.assert_not_called()
        self.assertIsNone(ACTIVE_RECORDS.get())

    def test_path_wrapper_uses_renamed_module(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'model.ifc'
            ifcopenshell.file(schema="IFC4").write(str(source))
            result = run_ifc_analysis(str(source))
            self.assertEqual(result['total_rooms'], 0)


if __name__ == "__main__":
    unittest.main()
