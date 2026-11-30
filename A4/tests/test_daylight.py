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
from common._recording import ACTIVE_RECORDS
from runall import run_analyses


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
            output = next((Path(directory) / 'analyse_model/results').glob('run-*/result.json'))
            expected_functions = {'analyse_model', 'get_storey_elevations',
                                  'detect_elevation_scale', 'find_windows_by_geometry', 'format_results'}
            self.assertEqual(files, {f'{name}/results/{output.parent.name}/result.json' for name in expected_functions})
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



if __name__ == "__main__":
    unittest.main()
