from mean_var_std import calculate
import test_module
import pprint

result = calculate([0,1,2,3,4,5,6,7,8])
pprint.pprint(result, width=120, sort_dicts=False)