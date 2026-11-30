import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

import ifcopenshell

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from format_results.src.main import format_results
from runall import run_analyses


class FormatTests(unittest.TestCase):
    def test_statuses_ratios_and_input_preservation(self):
        base = dict(global_id='room-guid', name='Office', long_name='Office',
                    floor_area=20.0, total_window_area=2.0, storey='Ground',
                    is_relevant=True, windows=[{'area': 2.0}])
        cases = [({}, 'OK'), ({'total_window_area': 1.9}, 'FAIL'),
                 ({'floor_area': None}, 'MISSING AREA'),
                 ({'floor_area': 0}, 'MISSING AREA'),
                 ({'windows': [{'area': None}]}, 'MISSING AREA'),
                 ({'long_name': 'Corridor'}, 'N/A'),
                 ({'is_relevant': False}, 'REVIEW USE')]
        results = dict(rooms=[{**base, **updates} for updates, _ in cases],
                       total_rooms=7, rooms_with_windows=7, total_windows=8,
                       windows_assigned=7, total_floor_area=100,
                       total_window_area=13.9, overall_ratio=13.9)
        before = copy.deepcopy(results)
        formatted = format_results(results)
        self.assertEqual(results, before)
        json.dumps(formatted, allow_nan=False)
        self.assertEqual([r['Screening status'] for r in formatted['rooms']],
                         [status for _, status in cases])
        self.assertEqual(formatted['rooms'][0]['Window-to-floor ratio (%)'], 10)
        self.assertEqual(formatted['summary']['Status counts']['MISSING AREA'], 3)
        self.assertEqual(formatted['summary']['Unassigned windows'], 1)
        self.assertEqual(format_results(results, threshold=11)['rooms'][0]['Screening status'], 'FAIL')

    def test_runner_saves_formatted_json_with_matching_run_id(self):
        with tempfile.TemporaryDirectory() as directory:
            run_analyses(ifcopenshell.file(schema='IFC4'), directory)
            path = next((Path(directory) / 'format_results/results').glob('run-*/result.json'))
            record = json.loads(path.read_text())
            self.assertEqual(record['call_count'], 1)
            output = record['calls'][0]['output']
            self.assertEqual(output['rooms'], [])
            self.assertEqual(sum(output['summary']['Status counts'].values()), 0)
            raw_path = Path(directory) / 'analyse_model/results' / path.parent.name / 'result.json'
            self.assertEqual(json.loads(raw_path.read_text())['run_id'], record['run_id'])


if __name__ == '__main__':
    unittest.main()
