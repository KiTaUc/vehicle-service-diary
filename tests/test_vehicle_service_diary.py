import importlib.util,unittest
from pathlib import Path
s=importlib.util.spec_from_file_location('x',Path(__file__).parents[1]/'src/vehicle_service_diary.py');x=importlib.util.module_from_spec(s);s.loader.exec_module(x)
class T(unittest.TestCase):
 def test_marks_due(self): self.assertEqual(x.due([{'odometer_km':1000,'next_service_km':1000}])[0]['state'],'due')
if __name__=='__main__':unittest.main()
