"""E-P7-3b: which sqlglot does a forked test child import when an overlay copy is put first on sys.path?
Usage: python3 e_p7_3b_overlay_shadowing_check.py <sqlglot clone> <overlay dir holding a sqlglot/ copy>
Finding (2026-11-21, sandbox, pytest 9.2.0 default import mode): pytest child imports the ORIGINAL tree (rootdir is
prepended because tests/ is a package), the unittest child imports the overlay. Read-only on both trees."""
import os, sys
os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"]="1"
import pytest
sq, ovl = sys.argv[1], sys.argv[2]
class P:
    def pytest_collection_finish(self, session):
        import sqlglot; print("PYTEST child sqlglot from:", sqlglot.__file__, file=sys.__stderr__)
pid=os.fork()
if pid==0:
    os.chdir(sq); sys.path.insert(0, ovl)
    pytest.main(["-q","-p","no:cacheprovider","tests/dialects/test_athena.py::TestAthena::test_ctas"], plugins=[P()])
    os._exit(0)
os.wait()
pid=os.fork()
if pid==0:
    os.chdir(sq); sys.path.insert(0, ovl); sys.path.insert(1, sq)
    import importlib; importlib.import_module("tests.dialects.test_athena"); import sqlglot
    print("UNITTEST child sqlglot from:", sqlglot.__file__, file=sys.__stderr__); os._exit(0)
os.wait()
