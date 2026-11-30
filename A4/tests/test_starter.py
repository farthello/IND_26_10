import ast
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import ifcopenshell
import ifcopenshell.guid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from analyse_model.src.main import analyse_model as analyse
from function_outputs import collect_results, write_function_results
from common.registry import FUNCTION_NAMES
from common._recording import ACTIVE_RECORDS
from runall import run_analyses


class StructureTests(unittest.TestCase):
    def test_each_function_has_its_own_module(self):
        self.assertEqual(len(FUNCTION_NAMES), 13)
        for name in FUNCTION_NAMES:
            path = ROOT / name / 'src' / 'main.py'
            functions = [n.name for n in ast.parse(path.read_text(encoding='utf-8-sig')).body if isinstance(n, ast.FunctionDef)]
            self.assertEqual(functions, [name])

    def test_calls_are_saved_and_previous_runs_preserved(self):
        model = ifcopenshell.file(schema='IFC4')
        for _ in range(2):
            model.create_entity('IfcSpace', GlobalId=ifcopenshell.guid.new(), Name='Office')
        original = model.to_string()
        expected = analyse(model)
        result = collect_results(analyse, model)
        self.assertEqual(model.to_string(), original)
        self.assertEqual({k: result[k] for k in expected}, expected)
        records = result['function_results']
        self.assertEqual(records['get_space_area']['call_count'], 2)
        self.assertNotIn('run_ifc_analysis', records)
        self.assertNotIn('get_window_area', records)
        self.assertIsNone(ACTIVE_RECORDS.get())
        with tempfile.TemporaryDirectory() as directory:
            write_function_results(result, Path(directory))
            previous_files = {p: p.read_bytes() for p in Path(directory).rglob('result.json')}
            self.assertEqual(len({p.parent.name for p in previous_files}), 1)
            for name in records:
                individual = next((Path(directory) / name / 'results').glob('run-*/result.json'))
                self.assertTrue(individual.parent.name.endswith(result['run_id']))
                self.assertEqual(json.loads(individual.read_text()), result['function_results'][name])
            second = collect_results(analyse, ifcopenshell.file(schema='IFC4'))
            write_function_results(second, Path(directory))
            self.assertNotIn('get_space_area', second['function_results'])
            self.assertNotEqual(second['run_id'], result['run_id'])
            self.assertEqual(len(list(Path(directory).rglob('*.json'))),
                             len(records) + len(second['function_results']))
            for path, content in previous_files.items():
                self.assertEqual(path.read_bytes(), content)

    def test_cli_from_another_directory_and_input_preservation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'small model.ifc'
            model = ifcopenshell.file(schema='IFC4')
            model.write(str(source))
            before = source.read_bytes()
            process = subprocess.run([sys.executable, '-B', str(ROOT / 'runall.py'), str(source),
                                      '--results-dir', str(root / 'output')], cwd=root,
                                     capture_output=True, text=True)
            self.assertEqual(process.returncode, 0, process.stderr)
            files = list((root / 'output').rglob('*.*'))
            expected_functions = {'analyse_model', 'get_storey_elevations',
                                  'detect_elevation_scale', 'find_windows_by_geometry', 'format_results'}
            self.assertEqual(len(files), len(expected_functions))
            run_folders = {p.parent.name for p in files}
            self.assertEqual(len(run_folders), 1)
            run_folder = run_folders.pop()
            self.assertRegex(run_folder, r'^run-\d{8}T\d{6}Z-[0-9a-f]{32}$')
            self.assertEqual({p.relative_to(root / 'output').as_posix() for p in files},
                             {f'{name}/results/{run_folder}/result.json' for name in expected_functions})
            self.assertEqual(process.stdout, '')
            self.assertEqual(before, source.read_bytes())

    def test_import_does_not_create_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            process = subprocess.run([sys.executable, '-B', '-c',
                f'import sys; sys.path.insert(0, {str(ROOT)!r}); import runall'],
                cwd=directory, capture_output=True, text=True)
            self.assertEqual(process.returncode, 0, process.stderr)
            self.assertEqual(list(Path(directory).iterdir()), [])


if __name__ == '__main__':
    unittest.main()
