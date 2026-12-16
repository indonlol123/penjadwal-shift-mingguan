import unittest
from main import jadwal
class T(unittest.TestCase):
    def test_jadwal(self):
        j=jadwal("Budi"); self.assertEqual(len(j),7); self.assertEqual(j["Senin"],"Pagi")
if __name__=="__main__": unittest.main()
