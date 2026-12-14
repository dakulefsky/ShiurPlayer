import pathlib,sys,unittest
from unittest.mock import Mock,patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'app'))
from window import PlayerWindow
class SuiteTests(unittest.TestCase):
 def test_switches_only_fixed_suite_apps_without_touching_player(self):
  window=Mock()
  with patch('os.startfile',create=True) as start:
   for target,uri in [(None,'sefer-suite://home'),('ktav','sefer-suite://launch?app=ktav'),('otzar-seforim','sefer-suite://launch?app=otzar-seforim')]:
    PlayerWindow.open_suite_home(window,target);start.assert_called_with(uri)
   with self.assertRaises(ValueError):PlayerWindow.open_suite_home(window,'cmd.exe')
  window.player.assert_not_called()
