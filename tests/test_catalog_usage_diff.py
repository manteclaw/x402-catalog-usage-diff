import sys, pathlib; sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from catalog_usage_diff import diff
def test_diff():
    d=diff(["/a","/b","/c"],[{"path":"/a","settled":True,"amount_usd":0.01},{"path":"/b"},{"path":"/b","prober":True}])
    assert d["settled_endpoints"]==["/a"] and d["exercised_never_settled"]==["/b"]
    assert d["never_exercised"]==["/c"] and d["prober_rows_excluded"]==1
